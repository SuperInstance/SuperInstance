# contracts/ — the contract standard (tier 2)

**Status: landing.** Sibling crew is building the `CONTRACT.md`
standard, the Lego-studs interface standard, and contracts for the
canonical crates in
[synergy-brainstorming](https://github.com/SuperInstance/synergy-brainstorming);
the mirror lands here as `contracts/CONTRACT.md` plus one
`contracts/<part>.md` per part.

A contract says what a part takes in, what it hands back, how it
fails, and what receipts it leaves — enough to wire it in without
reading source (tier 3). Studs are the shared interface shapes that
let parts snap together, extending the cell contract: inputs,
outputs, freshness, dependencies, receipts.

Until it lands, this file is a pointer. See
[../GREENHORN.md](../GREENHORN.md).
