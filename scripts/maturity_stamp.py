#!/usr/bin/env python3
"""Maturity stamp for canonical SuperInstance parts (item 5, greenhorn blueprint).

Executed checks (fresh shallow clone per part, never metadata-inferred):
  forbid_unsafe   #![forbid(unsafe_code)] in crate root (lib.rs/main.rs)
  zero_deps       [dependencies] in the crate's Cargo.toml is empty
                  (non-empty deps are listed in `deps`, i.e. flagged)
  doctest         `cargo test --doc` actually run, CARGO_BUILD_JOBS=2,
                  per-crate timeout; null = not run / no manifest found
  contract_md     CONTRACT.md present at repo or crate root
ready_for_agent = forbid_unsafe AND zero_deps AND doctest is True.
CONTRACT.md is stamped and reported but does not gate v1 readiness (the
contract standard is still rolling out; gating on it would stamp ~nothing
ready and teach agents to ignore the stamp). Revisit when coverage rises.

Selection: --include ids (default tonight's duplicate-resolution set) plus
--top N canonical parts ranked by crates.io downloads/versions from the
generate_parts cache. Babysit kill-switch: abort before a clone/build if
available memory < 1.5 GiB or 1-min load > 20 (fleet standing order).
Stdlib only. Outputs maturity.json + MATURITY.md; generate_parts.py merges
ready_for_agent from maturity.json (script integration, no hand edits).
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile, time

DEFAULT_INCLUDE = ["spectral-gap", "spectral-gap-cert", "certified-spectral-gap",
                   "e-process", "anytime-valid"]

def babysit():
    try:
        avail = None
        for line in open("/proc/meminfo"):
            if line.startswith("MemAvailable:"):
                avail = int(line.split()[1]) / 1048576  # GiB
        load = os.getloadavg()[0]
        if avail is not None and avail < 1.5:
            return f"avail mem {avail:.2f} GiB < 1.5 GiB"
        if load > 20:
            return f"load {load:.1f} > 20"
    except Exception:
        pass
    return None

def find_manifest(root, crate_id):
    """Cargo.toml whose [package] name == crate_id, shallowest first."""
    cands = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", "target")]
        if dirpath[len(root):].count(os.sep) > 3:
            dirs[:] = []
            continue
        if "Cargo.toml" in files:
            cands.append(os.path.join(dirpath, "Cargo.toml"))
    for path in sorted(cands, key=lambda p: (p.count(os.sep), p)):
        try:
            text = open(path, errors="replace").read()
        except OSError:
            continue
        m = re.search(r"\[package\](.*?)(?:\n\[|\Z)", text, re.S)
        if m and re.search(rf'^name\s*=\s*"{re.escape(crate_id)}"', m.group(1), re.M):
            return path, text
    return None, None

def parse_deps(toml):
    deps = []
    in_deps = False
    for line in toml.splitlines():
        s = line.strip()
        if s.startswith("["):
            in_deps = s in ("[dependencies]",) or bool(re.match(r"\[target\..*\.dependencies\]", s))
            continue
        if in_deps and s and not s.startswith("#") and "=" in s:
            deps.append(s.split("=")[0].strip().strip('"'))
    return sorted(set(deps))

def stamp(part, workdir, run_doctests, timeout):
    pid = part["id"]
    slug = part.get("repo") or f"SuperInstance/{pid}"
    result = {"id": pid, "repo": slug, "status": part["status"],
              "forbid_unsafe": None, "zero_deps": None, "deps": None,
              "doctest": None, "contract_md": None, "ready_for_agent": False,
              "basis": "not-run", "detail": ""}
    # Clone once per repo slug: monorepo parts (quilt-*) share one clone.
    dest = os.path.join(workdir, slug.replace("/", "_"))
    if not os.path.isdir(os.path.join(dest, ".git")):
        shutil.rmtree(dest, ignore_errors=True)
        env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
        try:
            clone = subprocess.run(["git", "clone", "--depth", "1", "--quiet",
                                    f"https://github.com/{slug}.git", dest],
                                   capture_output=True, text=True, timeout=120, env=env)
        except subprocess.TimeoutExpired:
            result["detail"] = "clone timeout >120s (large monorepo or network contention)"
            result["basis"] = "executed: clone attempt"
            return result
        if clone.returncode != 0:
            result["detail"] = f"clone failed: {clone.stderr.strip()[:160]}"
            return result
    manifest, toml = find_manifest(dest, pid)
    result["contract_md"] = os.path.exists(os.path.join(dest, "CONTRACT.md")) or \
        (manifest is not None and os.path.exists(os.path.join(os.path.dirname(manifest), "CONTRACT.md")))
    if manifest is None:
        result["detail"] = "no Cargo.toml with matching package name in repo"
        result["basis"] = "executed: clone+tree scan"
        return result
    crate_root = os.path.dirname(manifest)
    result["deps"] = parse_deps(toml)
    result["zero_deps"] = len(result["deps"]) == 0
    forbid = False
    for name in ("src/lib.rs", "src/main.rs"):
        p = os.path.join(crate_root, name)
        if os.path.exists(p) and "forbid(unsafe_code)" in open(p, errors="replace").read():
            forbid = True
    result["forbid_unsafe"] = forbid
    result["basis"] = "executed: clone+manifest+root scan"
    if run_doctests:
        if shutil.which("cargo") is None:
            result["detail"] = "cargo not on PATH; doctest not run"
        else:
            env = dict(os.environ, CARGO_BUILD_JOBS="2", CARGO_TERM_COLOR="never")
            try:
                t0 = time.time()
                run = subprocess.run(["cargo", "test", "--doc", "--manifest-path", manifest],
                                     capture_output=True, text=True, timeout=timeout, env=env)
                result["doctest"] = run.returncode == 0
                result["doctest_secs"] = round(time.time() - t0, 1)
                if run.returncode != 0:
                    tail = (run.stdout + run.stderr).strip().splitlines()[-3:]
                    result["detail"] = "doctest fail: " + " | ".join(tail)[:220]
                result["basis"] += "+cargo test --doc"
            except subprocess.TimeoutExpired:
                result["doctest"] = False
                result["detail"] = f"doctest timeout >{timeout}s"
    result["ready_for_agent"] = bool(result["forbid_unsafe"] and result["zero_deps"]
                                     and result["doctest"] is True
                                     and part["status"] != "deprecated")
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts", default="PARTS.jsonl")
    ap.add_argument("--crates-cache", default=".parts-crates-cache.json")
    ap.add_argument("--include", default=",".join(DEFAULT_INCLUDE))
    ap.add_argument("--top", type=int, default=20, help="top canonical by downloads/versions")
    ap.add_argument("--out-json", default="maturity.json")
    ap.add_argument("--out-md", default="MATURITY.md")
    ap.add_argument("--no-doctests", action="store_true")
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--merge-existing", action="store_true", help="merge into existing maturity.json")
    ap.add_argument("--keep-clones", default="", help="dir to keep shallow clones in (default temp, deleted)")
    args = ap.parse_args()

    parts = [json.loads(l) for l in open(args.parts) if l.strip()]
    by_id = {p["id"]: p for p in parts}
    selected = [i for i in args.include.split(",") if i and i in by_id]
    if args.top and os.path.exists(args.crates_cache):
        crates = {c["id"]: c for c in json.load(open(args.crates_cache))}
        canonical = [p["id"] for p in parts if p["status"] == "canonical" and p["id"] in crates]
        canonical.sort(key=lambda i: (-(crates[i].get("downloads") or 0),
                                      -(crates[i].get("num_versions") or 0), i))
        for i in canonical[:args.top]:
            if i not in selected:
                selected.append(i)
    results = {}
    workdir = args.keep_clones or tempfile.mkdtemp(prefix="maturity-")
    os.makedirs(workdir, exist_ok=True)
    try:
        for pid in selected:
            stop = babysit()
            if stop:
                print(f"BABYSIT STOP before {pid}: {stop}", file=sys.stderr)
                break
            print(f"stamping {pid} ...", flush=True)
            results[pid] = stamp(by_id[pid], workdir, not args.no_doctests, args.timeout)
            r = results[pid]
            print(f"  forbid={r['forbid_unsafe']} zero_deps={r['zero_deps']} doctest={r['doctest']} "
                  f"contract={r['contract_md']} ready={r['ready_for_agent']} {r['detail']}")
    finally:
        if not args.keep_clones:
            shutil.rmtree(workdir, ignore_errors=True)
    if args.merge_existing and os.path.exists(args.out_json):
        merged = json.load(open(args.out_json)).get("results", {})
        merged.update(results); results = merged; selected = list(results)
    ready = sum(r["ready_for_agent"] for r in results.values())
    doc = {"generated_by": "scripts/maturity_stamp.py",
           "checks_executed": "fresh shallow clone; manifest/root scan; cargo test --doc (CARGO_BUILD_JOBS=2) unless --no-doctests",
           "ready_rule": "forbid_unsafe AND zero_deps AND doctest pass AND not deprecated; CONTRACT.md stamped, not gating v1",
           "stamped": len(results), "ready_for_agent": ready, "results": results}
    json.dump(doc, open(args.out_json, "w"), indent=1, sort_keys=True)
    lines = ["# Maturity stamp", "",
             "Executed checks only (fresh shallow clones; `cargo test --doc`,",
             "`CARGO_BUILD_JOBS=2`). `ready_for_agent` = forbid-unsafe + zero-dep +",
             "doctest pass. CONTRACT.md is stamped, not gating v1. Unstamped parts",
             "have `ready_for_agent:false` in PARTS.jsonl meaning *unknown*, not failed.",
             "", f"Stamped: {len(results)} · ready_for_agent: {ready} · "
             f"CONTRACT.md present: {sum(1 for r in results.values() if r['contract_md'])}",
             "", "| id | status | forbid unsafe | zero deps | doctest | CONTRACT.md | ready | detail |",
             "|---|---|---|---|---|---|---|---|"]
    for pid in selected:
        if pid not in results:
            continue
        r = results[pid]
        fmt = lambda v: "—" if v is None else ("yes" if v else "no")
        lines.append(f"| {pid} | {r['status']} | {fmt(r['forbid_unsafe'])} | {fmt(r['zero_deps'])}"
                     f"{(' ('+', '.join(r['deps'])+')') if r['deps'] else ''} | {fmt(r['doctest'])} | "
                     f"{fmt(r['contract_md'])} | {'**yes**' if r['ready_for_agent'] else 'no'} | {r['detail']} |")
    lines += ["", "Regenerate: `python3 scripts/maturity_stamp.py --top 20` then",
              "`python3 scripts/generate_parts.py` (merges ready flags).", ""]
    open(args.out_md, "w").write("\n".join(lines))
    print(f"stamped={len(results)} ready={ready}")

if __name__ == "__main__":
    main()
