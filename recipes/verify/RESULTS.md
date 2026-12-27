# Verification results — 2026-12-27

Method: `verify/run.sh` on the Thor (aarch64, CARGO_BUILD_JOBS=2,
CARGO_NET_GIT_FETCH_WITH_CLI=true, `cargo run --locked` per bin).
Each `src/bin/<slug>.rs` is the recipe's Rust block verbatim.
Published bricks resolve from crates.io; pending-registry bricks are git
deps pinned by `Cargo.lock` revs. 15/15 compile, 15/15 run, exit 0.

| Recipe | Compile | Run | Evidence line |
|---|---|---|---|
| 01-bounded-control-loop | ok | ok | `ok drift=0.00e0 events=8` |
| 02-safe-multi-agent-delegation | ok | ok | `ok spent=2020` |
| 03-peek-proof-monitoring | ok | ok | `true discoveries >= 2, FDP <= Some(0.333…)`; `ok stopped=Some((16, 17))` |
| 04-exact-compression-telemetry | ok | ok | `ok sent=[10.0, 10.9, 12.0]`, Huffman round-trip asserted |
| 05-conservation-audit-pipeline | ok | ok | `ok gap=0.009631 fuel_left=50` |
| 06-spectral-gap-certificate-check | ok | ok | `certified=true lambda2 in [0.048943,0.048943] cheeger=0.100 (spectral-gap-cert, re-verified scratch)` |
| 07-exact-rotation-tracking | ok | ok | `ok angle=2.273037 steps=100000 rebases=2622` |
| 08-snap-sampled-sensor-loop | ok | ok | `ok snapped=9 sent=9` |
| 09-splat-mass-budget-pruning | ok | ok | `ok keep=[0, 3] updates=[0, 3, 1]` |
| 10-entropy-budget-codec-choice | ok | ok | `best=lz77 L=0.338 H0=4.397`; `honest H=4.405 bits` |
| 11-tile-pipeline | ok | ok | `ok score=0.568 version=1` |
| 12-fuel-metered-vm-job | ok | ok | `ok refunded=92 remaining=992` |
| 13-honest-uncertainty-estimate | ok | ok | `ok verdict=WellConditioned cs=[0.317,1.000]` |
| 14-perception-check-scheduling | ok | ok | `ok checks=2 fuel_left=99` |
| 15-consensus-obstruction-check | ok | ok | `ok obstruction=1.000 lambda2=3.000` |

Deficits / honest notes:
- Pending-registry (repo exists, not on crates.io at check 2026-12-27):
  deadband-primitive, invariant-flow, evolving-state-ledger, escrow-budget,
  escrow-crdt, e-process, seqe-guard, proof-carrying-decision,
  harmonic-entropy, entropy-estimators, spectral-gap-cert,
  sensor-geometry, splat-lattice, gaussian-eisenstein, agent-perception,
  obstruction-consensus. No blueprint name needed substitution — all exist.
- Published at verify time: conservation-core 0.1.3, entropy-codec 0.1.3,
  flux-vm-core 0.1.3, plato-tile-core 0.1.3, bearing-uncertainty 0.1.0,
  deadband-filter 0.1.0, fuel-meter 0.1.0, spectral-gap 0.1.0.
- `splat-lattice` full-history git fetch stalled (>4 min, both boxes);
  verification seeded cargo's git db with a `--depth 1` fetch of HEAD
  (1803d507…), after which `--locked` runs clean. A fresh clone of this
  harness may hit the same stall until splat-lattice publishes to crates.io.
- ProArt verification was abandoned: cargo package-cache lock held by the
  publish finisher + saturated git fetches. Thor numbers above are the record;
  no ProArt cross-check claimed.
- Bayesian optimization with constraints: no canonical crate verified, omitted.
