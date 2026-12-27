# RECIPES — assembly kits

Canonical: `SuperInstance/superinstance` `RECIPES/` (flagship entry point a minimal agent loads first).
Mirror: `SuperInstance/synergy-brainstorming` `RECIPES/` (working notes). Files identical; if they diverge, superinstance wins.
Each recipe: 1-line task, bricks+versions, when NOT to use, compilable Rust. `verify/` runs every example verbatim (`verify/run.sh`, CARGO_BUILD_JOBS=2).
Status words: `published` = crates.io version in the snippet; `pending-registry` = repo exists, git dep until publish, then swap to the named version.
Verified 2026-12-27: see `verify/RESULTS.md`. MIT.

- [01-bounded-control-loop.md](01-bounded-control-loop.md) — Run a control/state loop that cannot blow up, wakes only on real change, and ledgers every write. Bricks: deadband-primitive+invariant-flow+evolving-state-ledger.
- [02-safe-multi-agent-delegation.md](02-safe-multi-agent-delegation.md) — Delegate a shared budget to sub-agents so retries, partitions and late completions cannot double-spend. Bricks: escrow-budget+escrow-crdt+conservation-core.
- [03-peek-proof-monitoring.md](03-peek-proof-monitoring.md) — Monitor a stream / many hypotheses, peek after every observation, and stop early without inflating error. Bricks: e-process+seqe-guard+proof-carrying-decision.
- [04-exact-compression-telemetry.md](04-exact-compression-telemetry.md) — Send telemetry only on real change, price its entropy honestly, and compress with a measured-redundancy codec. Bricks: harmonic-entropy+entropy-codec+deadband-filter.
- [05-conservation-audit-pipeline.md](05-conservation-audit-pipeline.md) — Audit any transform pipeline: declare the budget, run it, prove nothing leaked and price how mixed it is. Bricks: conservation-core+fuel-meter.
- [06-spectral-gap-certificate-check.md](06-spectral-gap-certificate-check.md) — Decide if a graph/gossip topology mixes fast enough, with a certificate a third party can re-check. Bricks: spectral-gap+certified-spectral-gap+conservation-core.
- [07-exact-rotation-tracking.md](07-exact-rotation-tracking.md) — Track heading/tilt with zero norm drift using exact integer rotors (overflow is a typed error, not silent drift). Bricks: sensor-geometry+gaussian-eisenstein.
- [08-snap-sampled-sensor-loop.md](08-snap-sampled-sensor-loop.md) — Sample a sensor on boundary crossings under a hard budget instead of polling on a fixed clock. Bricks: sensor-geometry+deadband-filter.
- [09-splat-mass-budget-pruning.md](09-splat-mass-budget-pruning.md) — Prune/update a Gaussian-splat scene under a hard count/token budget, deterministically. Bricks: splat-lattice+conservation-core.
- [10-entropy-budget-codec-choice.md](10-entropy-budget-codec-choice.md) — Choose a codec by measured redundancy against an honest entropy estimate that refuses when data is too thin. Bricks: entropy-codec+entropy-estimators+harmonic-entropy.
- [11-tile-pipeline.md](11-tile-pipeline.md) — Ingest knowledge tiles through validate -> score -> dedup -> store with identity/provenance conserved. Bricks: plato-tile-core.
- [12-fuel-metered-vm-job.md](12-fuel-metered-vm-job.md) — Run an untrusted job in a VM whose fuel is conserved and split/refunded like a budget. Bricks: flux-vm-core+fuel-meter.
- [13-honest-uncertainty-estimate.md](13-honest-uncertainty-estimate.md) — Estimate a position/quantity only when the geometry/data can support it; otherwise return a typed refusal. Bricks: bearing-uncertainty+e-process.
- [14-perception-check-scheduling.md](14-perception-check-scheduling.md) — Decide when an agent should pay to look at the world: deadband skip, tell snap-check, staleness deadline, budget. Bricks: agent-perception+deadband-filter+fuel-meter.
- [15-consensus-obstruction-check.md](15-consensus-obstruction-check.md) — Measure whether disagreement is a real cycle (no scores explain it) before running a consensus protocol. Bricks: obstruction-consensus+spectral-gap.

Not covered: Bayesian optimization with constraints — no canonical SuperInstance crate verified 2026-12-27; do not invent one here.
