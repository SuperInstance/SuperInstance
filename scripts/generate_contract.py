#!/usr/bin/env python3
"""Generate CONTRACT.md for a Rust crate from its public API.

Usage:
  generate_contract.py <crate-dir> [--meta meta.json] [--write] [--example-file]

Extracts exact public signatures (pub fn/struct/enum/trait/type/const/use,
impl methods, trait methods) and Refusal/Error enum variants from src/**/*.rs.
Hand sections (Example / Invariants / When NOT to use) come from --meta JSON
({"example": "...", "invariants": [...], "when_not": "...", "refusals": "..."})
or are preserved from an existing CONTRACT.md; otherwise TODO placeholders
are emitted and MUST be hand-fixed before committing. The example is only
trustworthy once compiled: --example-file also writes it to
examples/contract_example.rs so `cargo check --example contract_example`
(or cargo test) verifies it against the real API.
"""
import argparse, json, re, sys
from pathlib import Path

def cargo_field(toml, field):
    m = re.search(rf'^{field}\s*=\s*"([^"]*)"', toml, re.M)
    return m.group(1) if m else ""

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

def extract(crate):
    sigs, enums = [], {}
    for path in sorted((crate / "src").rglob("*.rs")):
        rel = path.relative_to(crate / "src")
        file_prefix = "" if rel.name in ("lib.rs", "main.rs", "mod.rs") else "::".join(
            list(rel.parent.parts) + [rel.stem]) + "::"
        if rel.name == "mod.rs" and rel.parent.parts:
            file_prefix = "::".join(rel.parent.parts) + "::"
        lines = path.read_text(errors="replace").splitlines()
        depth = 0
        impl_ctx = []   # (depth_at_open, label)
        trait_ctx = []
        mod_ctx = []    # (depth_at_open, name)
        struct_ctx = [] # (depth_at_open, name) for pub fields
        enum_ctx = None  # (name, depth_at_open)
        test_depth = None
        i = 0
        while i < len(lines):
            raw = lines[i]
            line = raw.strip()
            opens, closes = raw.count("{"), raw.count("}")
            # skip #[cfg(test)] modules
            if re.match(r"#\[cfg\(test\)\]", line):
                # find following mod line, skip its block
                j = i + 1
                while j < len(lines) and "mod " not in lines[j]:
                    j += 1
                if j < len(lines):
                    d = 0; k = j
                    while k < len(lines):
                        d += lines[k].count("{") - lines[k].count("}")
                        if k > j and d <= 0:
                            break
                        k += 1
                    i = k + 1
                    continue
            impl_ctx = [c for c in impl_ctx if depth >= c[0]]
            trait_ctx = [c for c in trait_ctx if depth >= c[0]]
            mod_ctx = [c for c in mod_ctx if depth >= c[0]]
            struct_ctx = [c for c in struct_ctx if depth >= c[0]]
            if enum_ctx and depth < enum_ctx[1]:
                enum_ctx = None
            m = re.match(r"impl(?:<[^>]*>)?\s+(?:[\w:<>,\s]+\s+for\s+)?([\w:]+)", line)
            if m and "{" in line:
                impl_ctx.append((depth + 1, m.group(1).split("::")[-1]))
            m = re.match(r"pub(?:\(crate\))?\s+trait\s+(\w+)", line)
            if m:
                trait_ctx.append((depth + 1, m.group(1)))
            # enum variants
            if enum_ctx and depth == enum_ctx[1]:
                vm = re.match(r"([A-Z]\w*)\s*(\(|=|,|$)", line)
                if vm and not line.startswith("//"):
                    enums.setdefault(enum_ctx[0], []).append(norm(line.rstrip(",")))
            if struct_ctx and depth == struct_ctx[-1][0]:
                fm = re.match(r"pub\s+(\w+)\s*:\s*(.+?),?$", line)
                if fm:
                    sig = f"{file_prefix}{''.join(m[1]+'::' for m in mod_ctx)}{struct_ctx[-1][1]}.{fm.group(1)}: {norm(fm.group(2).rstrip(','))}"
                    if sig not in sigs: sigs.append(sig)
            mm = re.match(r"pub(?:\(crate\))?\s+mod\s+(\w+)\s*\{", line)
            if mm:
                mod_ctx.append((depth + 1, mm.group(1)))
            # signatures
            is_pub = bool(re.match(r"pub(\(crate\))?\s+(async\s+)?(unsafe\s+)?(const\s+)?(fn|struct|enum|trait|type|const|static|use|mod)\b", line))
            is_trait_fn = bool(trait_ctx) and bool(re.match(r"(async\s+)?fn\s+\w+", line))
            is_impl_fn = bool(impl_ctx) and bool(re.match(r"pub(\(crate\))?\s+(async\s+)?(unsafe\s+)?(const\s+)?fn\s+\w+", line))
            if is_pub or is_trait_fn:
                buf = line
                until_semi = bool(re.match(r"pub\s+(use|const|static|type)\b", line)) and "fn " not in line
                # accumulate until { or ; (use/const/type: until ;)
                while ((";" not in buf) if until_semi else ("{" not in buf and not buf.rstrip().endswith(";"))) and i + 1 < len(lines):
                    i += 1
                    buf += " " + lines[i].strip()
                sig = norm(buf if until_semi else buf.split("{")[0])
                sig = sig.rstrip(";").strip()
                if re.match(r"pub\s+(const|static)\b", sig) and " = " in sig:
                    head, val = sig.split(" = ", 1)
                    if len(val) > 40 or "{" in val:
                        sig = head
                # drop where-clause bodies keep signature readable but exact-ish
                prefix = file_prefix + "".join(m[1] + "::" for m in mod_ctx)
                if impl_ctx and re.match(r"pub\s+(const\s+fn|async\s+fn|unsafe\s+fn|fn|const|static)\b", sig):
                    sig = re.sub(r"^pub(\(crate\))?\s+", "", sig)
                    sig = re.sub(r"^((?:async\s+|unsafe\s+|const\s+)*fn|const|static)\s+",
                                 r"\1 " + prefix + impl_ctx[-1][1] + "::", sig)
                elif is_trait_fn and trait_ctx:
                    sig = re.sub(r"^(async\s+)?fn\s+", r"\1fn " + prefix + trait_ctx[-1][1] + "::", sig)
                elif prefix and not sig.startswith("pub use") and not sig.startswith("pub mod"):
                    sig = re.sub(r"^(pub\s+(?:async\s+|unsafe\s+|const\s+)*(?:fn|struct|enum|trait|type|const|static)\s+)",
                                 r"\1" + prefix, sig)
                if sig and sig not in sigs and "pub(crate)" not in sig:
                    sigs.append(sig)
                sm = re.match(r"pub\s+struct\s+(\w+)", line)
                if sm and "{" in buf:
                    struct_ctx.append((depth + 1, sm.group(1)))
                em = re.match(r"pub\s+enum\s+(\w+)", line)
                if em:
                    enum_ctx = (em.group(1), depth + 1)
                    enums.setdefault(em.group(1), [])
                # recompute depth over consumed lines is approximated below
                depth += buf.count("{") - buf.count("}") if "{" in buf else 0
                # if we opened a body, depth now includes it; closing handled linewise after
                i += 1
                continue
            depth += opens - closes
            i += 1
    return sigs, enums

def preserved(text, heading):
    m = re.search(rf"^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("crate")
    ap.add_argument("--meta")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--example-file", action="store_true")
    a = ap.parse_args()
    crate = Path(a.crate)
    toml = (crate / "Cargo.toml").read_text()
    name = cargo_field(toml, "name") or crate.name
    version = cargo_field(toml, "version")
    desc = cargo_field(toml, "description")
    lib = re.search(r"\[lib\][^\[]*?name\s*=\s*\"([^\"]+)\"", toml, re.S)
    import_name = (lib.group(1) if lib else name).replace("-", "_")
    meta = json.loads(Path(a.meta).read_text()) if a.meta else {}
    old = (crate / "CONTRACT.md").read_text() if (crate / "CONTRACT.md").exists() else ""
    sigs, enums = extract(crate)
    err_enums = {k: v for k, v in enums.items()
                 if re.search(r"Error|Refusal|Fault|Reject", k)}
    example = meta.get("example") or ""
    if not example and old:
        m = re.search(r"```rust\n(.*?)```", preserved(old, "Example"), re.S)
        example = m.group(1).strip() if m else ""
    if not example:
        example = f"use {import_name}::*;\n// TODO: hand-write a 5-line example, then compile-verify it."
    invariants = meta.get("invariants")
    inv_text = ("\n".join(f"- {x}" for x in invariants) if invariants
                else preserved(old, "Invariants guaranteed")
                or "- TODO: state invariants this crate guarantees (verified by tests).")
    when_not = (meta.get("when_not") or preserved(old, "When NOT to use")
                or "TODO: name the neighbouring tool / case this crate is wrong for.")
    # Agent-facing routing sections (STANDARDS.md, exact headings).
    near_miss = (meta.get("near_miss") or preserved(old, "Not this? Look next")
                 or "TODO: at least two near-misses: if you need X, not Y, use <crate> because ...")
    goes_with = (meta.get("goes_with") or preserved(old, "Goes with")
                 or "TODO: upstream producers, downstream consumers, one A -> this -> B recipe with exact handoff types.")
    help_improve = (meta.get("help_improve") or preserved(old, "Help improve / expand")
                    or "TODO: one-sitting invitations: file/function to touch, invariant a test must pin, done = command + expected result.")
    refusals = meta.get("refusals") or preserved(old, "Refusals / errors")
    if not refusals:
        if err_enums:
            refusals = "\n".join(
                f"- `{k}`: " + (", ".join(f"`{v}`" for v in vs) if vs else "(see signatures)")
                for k, vs in err_enums.items())
        else:
            refusals = ("- No named `Refusal`/`Error` enum in the public API; "
                        "fallible operations use the `Option`/`Result`/panic "
                        "behaviour shown in the signatures below.")
    out = f"""# {name} — contract

{desc} (v{version}; generated by `scripts/generate_contract.py`, hand sections verified.)

## Example

```rust
{example}
```

## Public signatures

```rust
""" + "\n".join(sigs) + f"""
```

## Refusals / errors

{refusals}

## Invariants guaranteed

{inv_text}

## When NOT to use

{when_not}

## Not this? Look next

{near_miss}

## Goes with

{goes_with}

## Help improve / expand

{help_improve}
"""
    if a.write:
        (crate / "CONTRACT.md").write_text(out)
        print(f"wrote {crate}/CONTRACT.md ({len(sigs)} signatures, {len(out.split())} words)")
    else:
        print(out)
    if a.example_file:
        ex = crate / "examples" / "contract_example.rs"
        ex.parent.mkdir(exist_ok=True)
        body = example if "fn main" in example else "fn main() {\n" + "\n".join(
            "    " + l if l.strip() else l for l in example.splitlines()) + "\n}\n"
        ex.write_text("// Compile-verified copy of the CONTRACT.md example.\n" + body)
        print(f"wrote {ex}")

if __name__ == "__main__":
    main()
