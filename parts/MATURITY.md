# Maturity stamp

Executed checks only (fresh shallow clones; `cargo test --doc`,
`CARGO_BUILD_JOBS=2`). `ready_for_agent` = forbid-unsafe + zero-dep +
doctest pass. CONTRACT.md is stamped, not gating v1. Unstamped parts
have `ready_for_agent:false` in PARTS.jsonl meaning *unknown*, not failed.

Stamped: 45 · ready_for_agent: 16 · CONTRACT.md present: 20

| id | status | forbid unsafe | zero deps | doctest | CONTRACT.md | ready | detail |
|---|---|---|---|---|---|---|---|
| ab-testing | canonical | no | no (serde, serde_json) | yes | no | no |  |
| anytime-valid | deprecated | yes | yes | yes | no | no |  |
| certified-spectral-gap | deprecated | yes | yes | yes | no | no |  |
| conservation-checker | canonical | no | no (serde, serde_json) | yes | no | no |  |
| constraint-crdt | canonical | no | no (serde, serde_json) | yes | no | no |  |
| constraint-theory-core | canonical | no | yes | yes | no | no |  |
| constraint-theory-llvm | canonical | no | no (libc, serde) | no | no | no | doctest fail:     Finished `test` profile [unoptimized + debuginfo] target(s) in 5.96s |    Doc-tests constraint_theory_llvm | error: doctest failed, to rerun pass `--doc` |
| constraint-theory-metrics | canonical | — | — | — | — | no | clone failed: remote: Repository not found.
fatal: repository 'https://github.com/SuperInstance/constraint-theory-metrics.git/' not found |
| convex-hull-rs | canonical | no | yes | yes | no | no |  |
| e-process | canonical | yes | yes | yes | no | **yes** |  |
| eisenstein | canonical | no | no (libm) | yes | no | no |  |
| flux-isa | canonical | — | — | — | — | no | clone timeout >180s (large monorepo or network contention) |
| flux-lucid | canonical | no | no (constraint-theory-llvm, holonomy-consensus, nalgebra, serde, spectral-conservation) | yes | no | no |  |
| fluxvm | canonical | no | no (regex) | yes | no | no |  |
| holonomy-consensus | canonical | no | no (serde) | yes | no | no |  |
| lau-category-theory | canonical | no | no (serde) | yes | no | no |  |
| observation-primitive | canonical | no | no (serde, serde_json) | yes | no | no |  |
| phi-address | canonical | no | no (blake2) | yes | no | no |  |
| plato-dcs | canonical | — | — | — | — | no | clone timeout >180s (large monorepo or network contention) |
| pythagorean48-codes | canonical | no | no (serde) | yes | no | no |  |
| quilt-cell | canonical | — | — | — | — | no | clone timeout >180s (large monorepo or network contention) |
| spectral-conservation | canonical | no | no (nalgebra, serde) | yes | no | no |  |
| spectral-gap | canonical | yes | yes | yes | no | **yes** |  |
| spectral-gap-cert | experimental | yes | yes | yes | no | **yes** |  |
| spectral-prosody | canonical | no | no (serde, serde_json) | yes | no | no |  |
| bayesopt-core | experimental | yes | yes | yes | yes | **yes** |  |
| coboundary-core | canonical | yes | yes | yes | yes | **yes** |  |
| si-commitment-scheme | canonical | yes | no (blake3, curve25519-dalek, rand, sha2) | yes | yes | no |  |
| conservation-core | canonical | yes | yes | yes | yes | **yes** |  |
| conservation-sheaf-flow | canonical | yes | no (nalgebra) | yes | yes | no |  |
| constraint-diffusion | experimental | yes | yes | yes | yes | **yes** |  |
| edge-conservation | canonical | no | yes | yes | yes | no |  |
| entropy-codec | canonical | yes | yes | yes | yes | **yes** |  |
| ergodic-transport | canonical | yes | no (nalgebra, rand) | yes | yes | no |  |
| evolving-state-ledger | experimental | yes | yes | yes | yes | **yes** |  |
| flux-algebra | canonical | yes | no (serde) | yes | yes | no |  |
| flux-vm-core | canonical | yes | yes | yes | yes | **yes** |  |
| si-homomorphic-hash | canonical | yes | no (curve25519-dalek, sha2) | yes | yes | no |  |
| invariant-flow | experimental | yes | yes | yes | yes | **yes** |  |
| plato-tile-core | canonical | yes | yes | yes | yes | **yes** |  |
| proof-carrying-decision | experimental | yes | yes | yes | yes | **yes** |  |
| sensor-geometry | experimental | yes | yes | yes | yes | **yes** |  |
| splat-lattice | experimental | yes | yes | yes | yes | **yes** |  |
| west-african-math | canonical | yes | yes | yes | yes | **yes** |  |
| si-zero-knowledge | canonical | yes | no (curve25519-dalek, rand, sha2) | yes | yes | no |  |

Regenerate: `python3 scripts/maturity_stamp.py --top 20` then
`python3 scripts/generate_parts.py` (merges ready flags).
