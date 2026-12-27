# Maturity stamp

Executed checks only (fresh shallow clones; `cargo test --doc`,
`CARGO_BUILD_JOBS=2`). `ready_for_agent` = forbid-unsafe + zero-dep +
doctest pass. CONTRACT.md is stamped, not gating v1. Unstamped parts
have `ready_for_agent:false` in PARTS.jsonl meaning *unknown*, not failed.

Stamped: 137 · ready_for_agent: 48 · CONTRACT.md present: 45

| id | status | forbid unsafe | zero deps | doctest | CONTRACT.md | ready | detail |
|---|---|---|---|---|---|---|---|
| ab-testing | canonical | no | no (serde, serde_json) | yes | no | no |  |
| anytime-valid | deprecated | yes | yes | yes | no | no |  |
| arithmetic-code | canonical | yes | yes | yes | yes | **yes** |  |
| b-tree-rs | canonical | no | yes | yes | no | no |  |
| bayesopt-core | experimental | yes | yes | yes | yes | **yes** |  |
| bwt-compress | canonical | yes | yes | yes | yes | **yes** |  |
| capability-spec | canonical | no | no (chrono, serde, serde_json, thiserror, toml) | yes | no | no |  |
| cathedral-probe | canonical | yes | no (serde, serde_json) | yes | yes | no |  |
| cellular-automata-rs | canonical | no | yes | yes | no | no |  |
| certified-spectral-gap | deprecated | yes | yes | yes | no | no |  |
| channel-capacity | canonical | no | yes | yes | no | no |  |
| cmidi-conservation | canonical | no | no (serde, serde_json) | yes | no | no |  |
| cmidi-core | canonical | no | no (serde, serde_json) | yes | no | no |  |
| coboundary-core | canonical | yes | yes | yes | yes | **yes** |  |
| collision-detect | canonical | no | yes | yes | no | no |  |
| compress-huffman-rs | canonical | yes | yes | yes | yes | **yes** |  |
| compress-lz77-rs | canonical | no | yes | yes | no | no |  |
| compress-rle-rs | canonical | no | yes | yes | no | no |  |
| compression-algorithms | canonical | no | no (serde) | yes | no | no |  |
| consensus-raft | canonical | no | yes | yes | no | no |  |
| conservation-checker | canonical | no | no (serde, serde_json) | yes | no | no |  |
| conservation-core | canonical | yes | yes | yes | yes | **yes** |  |
| conservation-sheaf-flow | canonical | yes | no (nalgebra) | yes | yes | no |  |
| conservation-verify | canonical | yes | yes | yes | no | **yes** |  |
| constraint-crdt | canonical | no | no (serde, serde_json) | yes | no | no |  |
| constraint-diffusion | experimental | yes | yes | yes | yes | **yes** |  |
| constraint-theory-core | canonical | no | yes | yes | no | no |  |
| constraint-theory-llvm | canonical | no | no (libc, serde) | no | no | no | doctest fail:     Finished `test` profile [unoptimized + debuginfo] target(s) in 5.96s |    Doc-tests constraint_theory_llvm | error: doctest failed, to rerun pass `--doc` |
| constraint-theory-metrics | canonical | — | — | — | — | no | clone failed: remote: Repository not found.
fatal: repository 'https://github.com/SuperInstance/constraint-theory-metrics.git/' not found |
| constraint-theory-nn | canonical | — | — | — | — | no | clone failed: fatal: could not read Username for 'https://github.com': terminal prompts disabled |
| construct-core | canonical | no | no (tokio) | yes | no | no |  |
| convex-hull-rs | canonical | yes | yes | yes | yes | **yes** |  |
| convex-rs | canonical | no | no (nalgebra, num-traits, serde) | yes | no | no |  |
| crackle-runtime | canonical | no | no (serde, serde_json) | yes | no | no |  |
| cuda-assembler | canonical | yes | yes | yes | yes | **yes** |  |
| cuda-energy | canonical | — | — | — | — | no | clone timeout >120s (large monorepo or network contention) |
| cudaclaw | canonical | no | no (cust, dotenv, nvml-wrapper, openai-api-rs, rand, reqwest, serde, serde_json, tempfile, tokio) | yes | no | no |  |
| decision-tree-rs | canonical | yes | yes | yes | yes | **yes** |  |
| delaunay-triang-rs | canonical | no | no (robust) | yes | no | no |  |
| difftop-rs | canonical | no | no (nalgebra, serde) | yes | no | no |  |
| e-process | canonical | yes | yes | yes | no | **yes** |  |
| ecc-codes | canonical | no | no (serde) | yes | no | no |  |
| edge-conservation | canonical | no | yes | yes | yes | no |  |
| eisenstein | canonical | no | no (libm) | yes | no | no |  |
| eisenstein-quantize | canonical | no | no (num-rational, num-traits, ternary-types) | yes | no | no |  |
| entropy-codec | canonical | yes | yes | yes | yes | **yes** |  |
| entropy-conservation | canonical | no | no (ndarray, serde, serde_json, thiserror) | yes | no | no |  |
| ergodic-theory | canonical | no | no (approx, nalgebra, serde) | yes | no | no |  |
| ergodic-transport | canonical | yes | no (nalgebra, rand) | yes | yes | no |  |
| evolving-state-ledger | experimental | yes | yes | yes | yes | **yes** |  |
| fair-shake | canonical | yes | yes | yes | no | **yes** |  |
| fibration-timing | canonical | no | no (serde) | yes | no | no |  |
| fir-filter | canonical | yes | yes | yes | yes | **yes** |  |
| flux-algebra | canonical | yes | no (serde) | yes | yes | no |  |
| flux-isa | canonical | — | — | — | — | no | clone timeout >180s (large monorepo or network contention) |
| flux-lucid | canonical | no | no (constraint-theory-llvm, holonomy-consensus, nalgebra, serde, spectral-conservation) | yes | no | no |  |
| flux-policy-tester | canonical | no | no (chrono, fluxvm, rand, serde, serde_yaml) | yes | no | no |  |
| flux-tensor-midi | canonical | — | — | — | — | no | clone timeout >120s (large monorepo or network contention) |
| flux-vm-core | canonical | yes | yes | yes | yes | **yes** |  |
| fluxvm | canonical | no | no (regex) | yes | no | no |  |
| freecps-core | canonical | yes | yes | yes | yes | **yes** |  |
| graph-coloring-rs | canonical | yes | yes | yes | yes | **yes** |  |
| graph-search-rs | canonical | yes | yes | yes | yes | **yes** |  |
| heat-spectral | canonical | no | no (serde, thiserror) | yes | no | no |  |
| hodge-consensus | canonical | no | no (serde) | yes | no | no |  |
| holodeck-rust | canonical | no | no (chrono, env_logger, reqwest, serde, serde_json, tokio, uuid) | yes | no | no |  |
| holonomy-consensus | canonical | no | no (serde) | yes | no | no |  |
| huffman-entropy | canonical | yes | yes | yes | yes | **yes** |  |
| interval-tree-rs | canonical | yes | yes | yes | yes | **yes** |  |
| invariant-flow | experimental | yes | yes | yes | yes | **yes** |  |
| lau-category-theory | canonical | no | no (serde) | yes | no | no |  |
| lau-conservation-laws | canonical | no | no (nalgebra, serde) | yes | no | no |  |
| lau-measure-agents | canonical | no | no (nalgebra, serde) | yes | no | no |  |
| lau-room-native | canonical | no | no (serde, serde_json) | yes | no | no |  |
| lau-shell-transport | canonical | no | no (libc, serde, serde_json, uuid) | yes | no | no |  |
| line-sweep-rs | canonical | no | yes | yes | no | no |  |
| negative-space-testing | canonical | no | no (serde) | yes | no | no |  |
| network-science | canonical | no | no (nalgebra, rand, rand_distr, rayon, serde) | yes | no | no |  |
| numerics-ode | canonical | — | — | — | — | no | clone timeout >120s (large monorepo or network contention) |
| observation-primitive | canonical | no | no (serde, serde_json) | yes | no | no |  |
| optimization-algorithms | canonical | no | no (nalgebra, rand, rand_distr, serde) | yes | no | no |  |
| penrose-memory | canonical | yes | yes | yes | yes | **yes** |  |
| persistence-agent | canonical | no | no (serde) | yes | no | no |  |
| phi-address | canonical | no | no (blake2) | yes | no | no |  |
| phi-lattice | canonical | no | no (phi-address) | yes | no | no |  |
| plato-dcs | canonical | — | — | — | — | no | clone timeout >180s (large monorepo or network contention) |
| plato-deploy-policy | canonical | yes | yes | yes | yes | **yes** |  |
| plato-kernel | canonical | no | no (anyhow, chrono, serde, serde_json, serde_yaml, thiserror, tokio, tracing, tracing-subscriber, uuid) | no | no | no | doctest fail:   Downloaded libc v0.2.185 |   Downloaded tokio v1.52.1 | error: no library targets found in package `plato-kernel` |
| plato-lab-guard | canonical | yes | yes | yes | yes | **yes** |  |
| plato-tile-core | canonical | yes | yes | yes | yes | **yes** |  |
| proof-carrying-decision | experimental | yes | yes | yes | yes | **yes** |  |
| pythagorean48 | canonical | yes | no (num-bigint, num-rational, num-traits) | yes | no | no |  |
| pythagorean48-codes | canonical | no | no (serde) | yes | no | no |  |
| queueing-theory | canonical | no | no (nalgebra, serde) | yes | no | no |  |
| quilt-cell | canonical | — | — | — | — | no | clone timeout >180s (large monorepo or network contention) |
| rigid-body | canonical | yes | yes | yes | yes | **yes** |  |
| robo-kalman-filter | canonical | — | — | — | no | no | no Cargo.toml with matching package name in repo |
| robo-pid-control | canonical | no | yes | yes | no | no |  |
| rusty-series | canonical | no | no (rand, serde) | yes | no | no |  |
| scheduling-rs | canonical | no | no (serde) | yes | no | no |  |
| sensor-geometry | experimental | yes | yes | yes | yes | **yes** |  |
| sheaf-coherence | canonical | no | no (serde) | yes | no | no |  |
| sheaf-cohomology | canonical | no | no (serde, serde_json) | yes | no | no |  |
| si-commitment-scheme | canonical | yes | no (blake3, curve25519-dalek, rand, sha2) | yes | yes | no |  |
| si-homomorphic-hash | canonical | yes | no (curve25519-dalek, sha2) | yes | yes | no |  |
| si-merkle-tree | canonical | no | no (blake3, sha2) | yes | no | no |  |
| si-zero-knowledge | canonical | yes | no (curve25519-dalek, rand, sha2) | yes | yes | no |  |
| spectral-conservation | canonical | no | no (nalgebra, serde) | yes | no | no |  |
| spectral-est | canonical | yes | yes | yes | yes | **yes** |  |
| spectral-gap | canonical | yes | yes | yes | no | **yes** |  |
| spectral-gap-cert | experimental | yes | yes | yes | no | **yes** |  |
| spectral-prosody | canonical | no | no (serde, serde_json) | yes | no | no |  |
| splat-lattice | experimental | yes | yes | yes | yes | **yes** |  |
| symplectic-opt | canonical | yes | yes | yes | yes | **yes** |  |
| tack-and-tell | canonical | yes | yes | yes | no | **yes** |  |
| tda-rs | canonical | no | no (itertools, nalgebra, rand, serde, serde_json) | yes | no | no |  |
| tempo-core | canonical | no | no (serde) | yes | no | no |  |
| ternary-bloom-filter | canonical | no | yes | yes | no | no |  |
| ternary-cell | canonical | yes | yes | yes | no | **yes** |  |
| ternary-channel | canonical | yes | yes | yes | no | **yes** |  |
| ternary-consensus | canonical | yes | yes | yes | yes | **yes** |  |
| ternary-entropy | canonical | yes | yes | yes | no | **yes** |  |
| ternary-graph | canonical | yes | no (ternary-types) | yes | yes | no |  |
| ternary-hash | canonical | yes | yes | yes | no | **yes** |  |
| ternary-lattice | canonical | yes | yes | yes | yes | **yes** |  |
| ternary-matrix | canonical | no | yes | yes | no | no |  |
| ternary-priority-queue | canonical | no | yes | yes | no | no |  |
| ternary-sketch | canonical | no | yes | yes | no | no |  |
| ternary-types | canonical | yes | no (serde) | yes | yes | no |  |
| ternary-version | canonical | no | yes | yes | no | no |  |
| token-stream | canonical | yes | yes | yes | yes | **yes** |  |
| tool-judge | canonical | yes | yes | yes | no | **yes** |  |
| triple-snap | canonical | yes | yes | yes | no | **yes** |  |
| trit-algebra | canonical | yes | yes | yes | no | **yes** |  |
| wave-conservation | canonical | yes | yes | yes | yes | **yes** |  |
| west-african-math | canonical | yes | yes | yes | yes | **yes** |  |
| witness-topology | canonical | no | no (serde) | yes | no | no |  |

Regenerate: `python3 scripts/maturity_stamp.py --top 20` then
`python3 scripts/generate_parts.py` (merges ready flags).
