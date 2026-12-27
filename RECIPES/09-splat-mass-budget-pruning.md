# Splat Mass-Budget Pruning
Task: Prune/update a Gaussian-splat scene under a hard count/token budget, deterministically.
Bricks: splat-lattice 0.2.1 (pending-registry); conservation-core 0.1.3 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: quality is judged perceptually with no hard budget, or splats carry view-dependent terms mass ignores.
```toml
dependencies = { splat-lattice = { git = "https://github.com/SuperInstance/splat-lattice" }, conservation-core = "0.1.3" }
```
```rust
use conservation_core::entropy;
use splat_lattice::{budget_select, deadband_filter, error_score, select_updates, splat_mass, TokenBank};
fn main() {
    let splats = [(0.9, [0.10, 0.10]), (0.5, [0.05, 0.05]), (0.2, [0.01, 0.01]), (0.8, [0.20, 0.05])];
    let masses: Vec<f64> = splats.iter().map(|s| splat_mass(s.0, s.1)).collect();
    let keep = budget_select(&masses, 2); // hard budget, deterministic
    assert_eq!(keep.len(), 2); let alive = deadband_filter(&masses, 0.001); // cheap cull first
    println!("mass spread={:.3} bits alive={alive:?}", entropy::shannon(&masses));
    let scores: Vec<f64> = splats.iter().map(|s| error_score(s.0, 0.05, 0.01)).collect();
    let mut bank = TokenBank::new(90.0, 270.0); let _overflow = bank.accrue();
    let budget = bank.spend(usize::MAX);
    let updates = select_updates(&scores, &[true, true, false, true], budget);
    println!("ok keep={keep:?} updates={updates:?}");
}
```
