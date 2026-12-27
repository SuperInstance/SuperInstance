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

---

## Landed 2026-12-27 (appended; pointer above kept as history)

20 verified contract cards are here, one per canonical part:
[bayesopt-core](bayesopt-core.md), [coboundary-core](coboundary-core.md), [conservation-core](conservation-core.md), [conservation-sheaf-flow](conservation-sheaf-flow.md), [constraint-diffusion](constraint-diffusion.md), [edge-conservation](edge-conservation.md), [entropy-codec](entropy-codec.md), [ergodic-transport](ergodic-transport.md), [evolving-state-ledger](evolving-state-ledger.md), [flux-algebra](flux-algebra.md), [flux-vm-core](flux-vm-core.md), [invariant-flow](invariant-flow.md), [plato-tile-core](plato-tile-core.md), [proof-carrying-decision](proof-carrying-decision.md), [sensor-geometry](sensor-geometry.md), [si-commitment-scheme](si-commitment-scheme.md), [si-homomorphic-hash](si-homomorphic-hash.md), [si-zero-knowledge](si-zero-knowledge.md), [splat-lattice](splat-lattice.md), [west-african-math](west-african-math.md).
Each card: ~5-line compile-verified example, exact public signatures,
refusal/error variants, invariants, when-NOT-to-use. The identical
`CONTRACT.md` lives at each part's own repo root; the standard is
[`../STANDARDS.md`](../STANDARDS.md), generator
`../scripts/generate_contract.py`. Near miss: check the catalog line in
[`../parts/PARTS.jsonl`](../parts/PARTS.jsonl) first — `when_NOT_to_use`
routes you to the right part. Add a card for a part you prove; keep the
example compiling.

## Landed 2026-12-27 lane A2 (appended)

16 more verified contract cards: [conservation-verify](conservation-verify.md), [e-process](e-process.md), [spectral-gap](spectral-gap.md), [spectral-gap-cert](spectral-gap-cert.md), [ternary-cell](ternary-cell.md), [ternary-channel](ternary-channel.md), [ternary-entropy](ternary-entropy.md), [ternary-hash](ternary-hash.md), [fir-filter](fir-filter.md), [interval-tree-rs](interval-tree-rs.md), [graph-search-rs](graph-search-rs.md), [huffman-entropy](huffman-entropy.md), [spectral-est](spectral-est.md), [symplectic-opt](symplectic-opt.md), [decision-tree-rs](decision-tree-rs.md), [wave-conservation](wave-conservation.md). The first 8 complete the ready_for_agent set (3 already had CONTRACT.md upstream; near-miss/goes-with/help-improve sections appended); the last 8 are the next stamp slice (forbid-unsafe + zero-dep + doctest + CONTRACT, now ready_for_agent). Identical CONTRACT.md lives at each part's repo root; examples compile-verified (`cargo test --example contract_example` + `--doc`, ProArt).

## Landed 2026-12-27 lane B2 (appended)

9 more verified contract cards: [bwt-compress](bwt-compress.md), [convex-hull-rs](convex-hull-rs.md), [cuda-assembler](cuda-assembler.md), [penrose-memory](penrose-memory.md), [plato-lab-guard](plato-lab-guard.md), [rigid-body](rigid-body.md), [ternary-lattice](ternary-lattice.md), [ternary-graph](ternary-graph.md), [freecps-core](freecps-core.md). 8 complete the near-ready set (forbid-unsafe + zero-dep + doctest + CONTRACT, now ready_for_agent; ternary-graph carries one flagged dep, ternary-types). Identical CONTRACT.md lives at each part's repo/crate root; examples compile-verified (`cargo test --example contract_example` + `--doc`, ProArt). Flagged, not done: constraint-theory-core and edge-conservation cannot take forbid(unsafe_code) yet (unsafe SIMD / unsafe in tests) - see maturity detail.

## Landed 2026-12-27 catalog-next (appended)

10 more verified contract cards, completing the ready_for_agent set
lacking a flagship card: [arithmetic-code](arithmetic-code.md),
[compress-huffman-rs](compress-huffman-rs.md),
[fair-shake](fair-shake.md), [graph-coloring-rs](graph-coloring-rs.md),
[plato-deploy-policy](plato-deploy-policy.md),
[tack-and-tell](tack-and-tell.md),
[ternary-consensus](ternary-consensus.md),
[token-stream](token-stream.md), [tool-judge](tool-judge.md),
[triple-snap](triple-snap.md). Identical CONTRACT.md lives at each
part's repo root (fair-shake, tack-and-tell, tool-judge and
triple-snap gained theirs this slice, patch bumps enqueued with the
sequencer); examples compile-verified AND run
(cargo run --example contract_example + cargo test --doc, Thor).

## Landed 2026-12-27 catalog slice2 (appended)

12 more verified contract cards (67 total): ready-but-cardless
[plato-deadband](plato-deadband.md),
[plato-tile-search](plato-tile-search.md),
[ternary-flux](ternary-flux.md), [ternary-replay](ternary-replay.md),
plus near-ready canonicals gaining `#![forbid(unsafe_code)]` + CONTRACT
(now ready_for_agent): [b-tree-rs](b-tree-rs.md),
[cellular-automata-rs](cellular-automata-rs.md),
[channel-capacity](channel-capacity.md),
[collision-detect](collision-detect.md),
[compress-lz77-rs](compress-lz77-rs.md),
[compress-rle-rs](compress-rle-rs.md), [flux-ast](flux-ast.md),
[line-sweep-rs](line-sweep-rs.md). Identical CONTRACT.md lives at each
part's repo root (flux-ast via PR #4, protected master); examples
compile-verified AND run (`cargo run --example contract_example` +
`cargo test --doc`, ProArt, CARGO_BUILD_JOBS=2); patch bumps enqueued
with the sequencer only. Maturity: stamped 173 -> 221,
ready_for_agent 52 -> 65, CONTRACT.md present 49 -> 61; generic
when_NOT_to_use 265 -> 245 (outside-role now 0).
