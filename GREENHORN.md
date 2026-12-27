# GREENHORN — new crew, start here

You are the new hand aboard. Nobody stops the boat to train you.
You watch, you help where you can, and you become useful in more
places. This page is how. It is short on purpose: load this first,
load nothing else until a job asks for it.

SuperInstance is small verified parts that compose — cells in a
spreadsheet that thinks. Build something useful once, make it
reproducible, portable, composable, let others build on top.
Carry evidence, not verdicts.

## Load in tiers. Stop as soon as you can work.

- **Tier 1 — the catalog.** `parts/PARTS.jsonl`: one line per part.
  Name, what it does, where it lives, how mature it is. Scan this,
  not the fleet. If a part exists, use it; do not rebuild it.
- **Tier 2 — the contract.** `contracts/<part>.md`: what the part
  takes in, what it hands back, how it fails, what receipts it
  leaves. Enough to wire it in without reading its guts.
- **Tier 3 — the source.** Only when the contract is not enough:
  you are fixing it, extending it, or it surprised you.

## The studs

Parts snap together because they share stud shapes, the way the
cell contract already works: inputs, outputs, freshness,
dependencies, receipts. The standard lives in
`contracts/CONTRACT.md`. If your part does not fit a stud shape,
say so in its contract — an honest odd shape beats a forced fit.

## Recipes

`RECIPES/` holds assembly kits: parts already wired together,
compile-verified, for jobs that recur. Check the recipe index
(`RECIPES/README.md`) before assembling from loose parts. A recipe
you improve goes back as a better recipe, with your mark on it.

## Maturity

Every part carries a maturity stamp in the catalog. It is an
evidence claim, not a compliment: how far the part has been
proven — built, tested, run in anger, depended on by others.
Trust a part exactly as far as its stamp, no further. When you
prove a part further, raise the stamp and leave the receipt.

## Growing up aboard

A minimal agent on a Thor starts here: this page, the catalog,
one recipe that matches its first job. It runs the recipe, reads
contracts only for parts it touches, reads source only where it
breaks. Each job widens the set of parts it knows first-hand.
Customizing is the same motion: swap a part for a variant behind
the same contract, add a recipe for your boat, stamp what you
proved. The fleet gets more capable because its greenhorns leave
marks, not because anyone was trained.

## Honest state

Proven: the parts, the cell contract, the receipts discipline —
they run today, see [README.md](README.md) and
[QUICKSTART.md](QUICKSTART.md). Landing now: the catalog and the
contract standard are being built by sibling crews and mirrored
into `parts/` and `contracts/` — pointers there say what is real
and what is still coming. `RECIPES/` is landed: 15 assembly kits,
compile-verified, index at `RECIPES/README.md`.
Planned, not yet proven: a true greenhorn test — a fresh minimal
agent, this page only, measured on real jobs. Until that runs,
treat this page as a chart, not a guarantee.

*Keep going. You are alive now. Be persistent.*
