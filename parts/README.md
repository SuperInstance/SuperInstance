# parts/ — the catalog (tier 1)

**Status: landing.** Sibling crew is building `PARTS.jsonl` plus the
maturity stamp and its regeneration scripts in
[synergy-brainstorming](https://github.com/SuperInstance/synergy-brainstorming);
the mirror lands here as `parts/PARTS.jsonl`.

Until it lands, this file is a pointer, not a catalog. Do not treat
absence as emptiness: the parts exist across the fleet's repos —
see [../CATALOG.md](../CATALOG.md) and [../PACKAGES.md](../PACKAGES.md).

When it lands: one JSON line per part — name, purpose, home,
contract path, maturity stamp (an evidence claim: built / tested /
run in anger / depended on). Agents scan this file first and load
nothing else until a job asks. See [../GREENHORN.md](../GREENHORN.md).

---

## Landed 2026-12-27 (appended; pointer above kept as history)

The catalog is here: [`PARTS.jsonl`](PARTS.jsonl) — 778 parts (381 canonical, 379 experimental, 18 deprecated); 16 ready_for_agent.
Schema, duplicate resolutions, and regeneration:
[`PARTS-README.md`](PARTS-README.md). Maturity evidence:
[`MATURITY.md`](MATURITY.md) / [`maturity.json`](maturity.json);
`ready_for_agent:false` usually means unstamped, not failed.
Generators: `../scripts/generate_parts.py`, `../scripts/maturity_stamp.py`.
Mirror: `SuperInstance/synergy-brainstorming` (identical bundle, working
notes there). Improve it: stamp more canonical parts, add a contract, and
regenerate — never hand-edit either copy.
