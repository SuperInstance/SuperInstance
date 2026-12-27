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
