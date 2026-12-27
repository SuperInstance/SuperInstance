#!/usr/bin/env python3
"""Deterministic recipe selector + REJECT short-circuit for greenhorn agents.

No training, no model in the selection loop. Measured basis (2026-12-27):
- Recipe tier is load-bearing (0.6B: PARTS alone 3.79 -> +recipe 8.20/10;
  Qwen4 + recipe 8.80). Wrong recipe anchors completely (0.6B 8.20 -> 3.40)
  and NO prompt fence text un-anchors it (guard-v1/v2 both net-negative
  somewhere). Prevention is the only guard that fires.
- Selector ranking: field-weighted TF-IDF, top-1 15/15 tuned paraphrases
  AND 15/15 blind held-out match tasks; REJECT 4/4 + 4/4 no-match tasks.
- BUT a REJECT *fence* does not make a minimal model refuse: on 4/4
  held-out no-match tasks the 0.6B invented assemblies of 5-13 bricks.
  => REJECT must short-circuit IN CODE: `run_task` returns a refusal
     WITHOUT invoking the model at all. That is this module's contract,
     and test_selector.py proves zero model invocations on no-match.

Known deficit, stated plainly: the absolute threshold (0.12) false-withholds
the correct recipe on some real matches (held-out H04 top 0.0945, H06
0.1116; no-match max 0.0926 -- distributions overlap, no clean cut in that
sample). A 0.09-0.12 inject-with-fence band is proposed but NOT adopted:
tuning the cut on the held-out set would repeat the original sin. It needs
its own fresh held-out pass. Until then REJECT = refuse, honestly.

Ship rule encoded here: selector + REJECT-withholding (short-circuit) +
routed-REJECTED hint, NO partial-match fence text (measured net-negative:
diagnosis without a selection budget licenses over-selection). PARTIAL is
computed and returned for logging / escalation to a human or bigger model,
never injected into the prompt.

Catalog input accepts both schemas in the wild:
  prompt catalog: {"name": ..., "does": ..., "when_NOT_to_use": ...}
  flagship parts: {"id": ..., "role": ..., "when_NOT_to_use": ...}
"""
import collections
import json
import math
import pathlib
import re

STOP = set("""a an the and or of to in on for with without under over into from by at as is are be
it its this that these those you your we our can cannot must only when where which who what how
build make run use using used need needs want job task part parts brick bricks recipe""".split())


def stem(w):
    for suf in ("ing", "edly", "edness", "ation", "ition", "ions", "ion", "ies", "ied",
                "ers", "er", "ed", "es", "ly", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            w = w[:-len(suf)]
            if suf in ("ies", "ied"):
                w += "y"
            break
    return w


SYN = {  # domain synonyms a greenhorn task may use for catalog words
    "transmit": "send", "transmission": "send", "report": "send", "publish": "send",
    "spend": "budget", "spending": "budget", "cost": "budget", "price": "budget",
    "wake": "change", "wakes": "change", "poll": "sample", "polling": "sample",
    "verify": "audit", "verified": "audit", "prove": "audit", "proof": "certificate",
    "check": "audit", "balance": "conserv", "leak": "drift", "bounded": "bound",
    "limit": "budget", "cap": "budget", "hard": "budget", "refuse": "refus",
    "refuses": "refus", "overspend": "budget", "mixing": "mix",
    "topology": "graph", "gossip": "graph", "heading": "rotation",
    "tilt": "rotation", "delegate": "agent", "sub": "agent", "retry": "agent",
    "compress": "codec", "compression": "codec", "telemetry": "send",
    "pruning": "prune", "scene": "splat", "ingest": "tile",
    "untrusted": "vm", "estimate": "uncertainty", "position": "bearing",
    "look": "perception", "disagreement": "consensus", "cycle": "consensus",
    "reading": "sensor", "boundary": "snap", "crossing": "snap",
    "log": "ledger", "logs": "ledger", "write": "ledger", "changed": "change",
    "enough": "deadband", "matter": "deadband", "allowance": "budget",
    "worker": "agent", "workers": "agent", "converge": "mix",
    "converges": "mix", "convergence": "mix", "quantity": "total",
    "violate": "break", "violates": "break", "append": "ledger",
    "record": "ledger", "skip": "deadband", "moved": "change",
    "outsider": "third", "twice": "double",
}


def toks(text):
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w in STOP or len(w) < 3:
            continue
        out.append(stem(SYN.get(w, w)))
    return out


def _catalog_entry(obj):
    """Normalize prompt-catalog and flagship-parts schemas to one shape."""
    name = obj.get("name") or obj.get("id")
    does = obj.get("does") or obj.get("role") or ""
    if not name:
        return None
    return {"name": name, "does": does,
            "when_NOT_to_use": obj.get("when_NOT_to_use", "")}


def parse_recipe(path):
    text = pathlib.Path(path).read_text()
    title = re.search(r"^# (.+)", text, re.M).group(1)
    task = re.search(r"^Task: (.+)", text, re.M).group(1)
    bricks_line = re.search(r"^Bricks: (.+)", text, re.M).group(1)
    bricks = re.findall(r"([a-z][a-z0-9-]+) \d+\.\d+\.\d+", bricks_line)
    notto = re.search(r"^When NOT to use: (.+)", text, re.M).group(1)
    return dict(id=pathlib.Path(path).name[:2], file=pathlib.Path(path).name,
                title=title, task=task, bricks=bricks, notto=notto, text=text)


class Selector:
    ABS_MIN = 0.12     # below this, REJECT: refuse in code, no model call
    CLAUSE_MIN = 0.15  # clause covered if cosine vs chosen bricks >= this

    def __init__(self, recipes_dir, catalog_lines):
        self.catalog = [e for e in (_catalog_entry(json.loads(l))
                                    for l in catalog_lines
                                    if l.strip().startswith("{")) if e]
        self.does = {c["name"]: c["does"] + " " + c["name"].replace("-", " ")
                     for c in self.catalog}
        self.recipes = [parse_recipe(p) for p in
                        sorted(pathlib.Path(recipes_dir).glob("[0-9]*.md"))]
        if not self.recipes:
            raise ValueError(f"no recipes found in {recipes_dir}")
        self.docs = []
        for r in self.recipes:
            fields = [(r["title"] + " " + r["task"], 3.0),
                      (" ".join(b.replace("-", " ") + " " + self.does.get(b, "")
                                for b in r["bricks"]), 2.0),
                      (r["text"], 0.5)]
            tf = collections.Counter()
            for txt, w in fields:
                for t in toks(txt):
                    tf[t] += w
            self.docs.append(tf)
        df = collections.Counter()
        for tf in self.docs:
            for t in tf:
                df[t] += 1
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) + 0.5
                    for t, c in df.items()}
        self.docvec = []
        for tf in self.docs:
            v = {t: (1 + math.log(c)) * self.idf.get(t, 1.0)
                 for t, c in tf.items()}
            norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
            self.docvec.append({t: x / norm for t, x in v.items()})

    def _qvec(self, text):
        qt = collections.Counter(toks(text))
        qv = {t: (1 + math.log(c)) * self.idf.get(t, 1.5)
              for t, c in qt.items()}
        norm = math.sqrt(sum(x * x for x in qv.values())) or 1.0
        return {t: x / norm for t, x in qv.items()}

    def rank(self, task):
        qv = self._qvec(task)
        scored = []
        for r, dv in zip(self.recipes, self.docvec):
            s = sum(qv[t] * dv.get(t, 0.0) for t in qv)
            # When-NOT overlap kept as a logged signal, weight 0: NOT
            # clauses name the positive conditions negated, so penalizing
            # overlap punishes the correct recipe (measured P02/P05).
            not_toks = set(toks(r["notto"]))
            scored.append(dict(
                id=r["id"], file=r["file"], bricks=r["bricks"],
                score=round(s, 4),
                not_overlap=round(sum(qv[t] for t in qv if t in not_toks), 4),
                adj=round(s, 4)))
        return sorted(scored, key=lambda x: -x["adj"])

    def clauses(self, task):
        parts = re.split(r"\(\d+\)|;\s*|,\s+and\s+", task)
        parts = [p.strip(" .") for p in parts if len(toks(p)) >= 3]
        return parts if len(parts) > 1 else [task]

    def clause_coverage(self, task, recipe_id):
        # Coverage vs the recipe's BRICKS, not recipe prose: recipe 08
        # mentions "hard budget" but ships no budget brick; prose coverage
        # would call that requirement covered. It is not.
        r = next(r for r in self.recipes if r["id"] == recipe_id)
        tf = collections.Counter()
        for b in r["bricks"]:
            for t in toks(b.replace("-", " ") + " " + self.does.get(b, "")):
                tf[t] += 2.0
        v = {t: (1 + math.log(c)) * self.idf.get(t, 1.0) for t, c in tf.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        dv = {t: x / norm for t, x in v.items()}
        out = []
        for cl in self.clauses(task):
            qv = self._qvec(cl)
            out.append((cl, round(sum(qv[t] * dv.get(t, 0.0) for t in qv), 3)))
        return out

    def routed_rejected(self, task, chosen_bricks, uncovered=()):
        """Nearest catalog brick NOT chosen: the deterministic near-miss a
        minimal model cannot name itself (0-1/5 unaided; routed hint
        measured +0.41/10 at 0.6B held-out)."""
        qt = set(toks(task))
        unc_t = set(toks(" ".join(uncovered)))
        best, best_s = None, -1
        for c in self.catalog:
            if c["name"] in chosen_bricks:
                continue
            if len(unc_t & set(toks(c["name"].replace("-", " ") + " " +
                                    c["does"]))) >= 2:
                continue  # covers an uncovered requirement: core, not near-miss
            name_t = set(c["name"].split("-"))
            if any(len(name_t & set(b.split("-"))) >= 2 for b in chosen_bricks):
                continue  # sibling variant of a chosen brick
            name_t = set(toks(c["name"].replace("-", " ")))
            does_t = set(toks(c["does"]))
            s = (2 * len(qt & name_t) + len(qt & does_t)) / \
                (len(name_t | does_t) ** 0.5 or 1)
            if s > best_s:
                best, best_s = c, s
        return best

    def decide(self, task, forced_id=None):
        ranked = self.rank(task)
        top = ranked[0]
        if forced_id:  # evaluation only: guard still scores the forced recipe
            top = next(x for x in ranked if x["id"] == forced_id)
        cov = self.clause_coverage(task, top["id"])
        uncovered = [c for c, s in cov if s < self.CLAUSE_MIN]
        if top["adj"] < self.ABS_MIN and not forced_id:
            verdict = "REJECT"
        elif uncovered:
            verdict = "PARTIAL"
        else:
            verdict = "ACCEPT"
        return dict(ranked=ranked, chosen=top, verdict=verdict, coverage=cov,
                    uncovered=uncovered,
                    margin=round(ranked[0]["adj"] - ranked[1]["adj"], 4)
                    if len(ranked) > 1 else ranked[0]["adj"],
                    routed_rejected=self.routed_rejected(
                        task, set(top["bricks"]), uncovered))

    def build_prompt(self, task, decision, catalog_text=""):
        """Prompt for ACCEPT/PARTIAL. No PARTIAL fence (measured harmful);
        PARTIAL travels in the result dict for logging/escalation only.
        Never call this for REJECT -- run_task refuses before any prompt."""
        d = decision
        assert d["verdict"] != "REJECT", "REJECT must short-circuit, not prompt"
        recipe = next(r for r in self.recipes if r["id"] == d["chosen"]["id"])
        parts = ["/no_think",
                 "You are a minimal agent. Below is PARTS.jsonl, your only "
                 "catalog. One JSON line per part: name, does, "
                 "when_NOT_to_use, status, ready_for_agent.", "", catalog_text,
                 "", "--- RECIPE tier (a verified assembly kit that may "
                 "match this job) ---", recipe["text"]]
        rj = d["routed_rejected"]
        if rj:
            parts.append(
                f"Near-miss candidate (deterministic routing): {rj['name']} "
                f"— when_NOT_to_use: \"{rj['when_NOT_to_use']}\". "
                f"Do not select it; name it in REJECTED with that reason.")
        parts += ["", f"TASK: {task}", "",
                  "Answer with exactly: BRICKS: comma-separated part names "
                  "from the catalog only. WIRING: numbered steps, each step "
                  "naming the brick and what it receives and hands on. "
                  "REJECTED: one near-miss part you considered and why its "
                  "when_NOT_to_use ruled it out. Do not invent parts. Pick "
                  "as few bricks as the job needs."]
        return "\n".join(parts)


def run_task(selector, task, model_call, catalog_text=""):
    """The REJECT short-circuit. `model_call(prompt) -> str` is invoked
    exactly once for ACCEPT/PARTIAL and ZERO times for REJECT.

    Returns a dict: status "refused" (no model call, no prompt built, no
    bricks invented) or "answered" with the model output. The decision
    (verdict, scores, uncovered clauses) is always included for logging.
    """
    decision = selector.decide(task)
    if decision["verdict"] == "REJECT":
        return {
            "status": "refused",
            "reason": ("no recipe matches this job (top score "
                       f"{decision['chosen']['adj']} < {Selector.ABS_MIN}); "
                       "refusing in code before any model call rather than "
                       "letting a minimal model invent an assembly"),
            "model_invocations": 0,
            "decision": decision,
        }
    prompt = selector.build_prompt(task, decision, catalog_text)
    output = model_call(prompt)
    return {"status": "answered", "output": output, "prompt": prompt,
            "model_invocations": 1, "decision": decision}


if __name__ == "__main__":
    import sys
    # usage: selector.py RECIPES_DIR CATALOG.jsonl "task text"
    sel = Selector(sys.argv[1], pathlib.Path(sys.argv[2]).read_text().splitlines())
    d = sel.decide(sys.argv[3])
    print(json.dumps({k: d[k] for k in
                      ("verdict", "chosen", "margin", "uncovered")}, indent=1))
    if d["verdict"] == "REJECT":
        print("REFUSED in code: model would not be called.")
        sys.exit(2)
