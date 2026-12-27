# Bounded Control Loop
Task: Run a control/state loop that cannot blow up, wakes only on real change, and ledgers every write.
Bricks: deadband-primitive 0.1.1 (pending-registry); invariant-flow 0.1.1 (pending-registry); evolving-state-ledger 0.1.1 (pending-registry). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: the true budget genuinely grows/shrinks undeclared, or you need stiff/accuracy-first integration (invariant != accuracy).
```toml
dependencies = { deadband-primitive = { git = "https://github.com/SuperInstance/deadband-primitive" }, invariant-flow = { git = "https://github.com/SuperInstance/invariant-flow" }, evolving-state-ledger = { git = "https://github.com/SuperInstance/evolving-state-ledger" } }
```
```rust
use deadband_primitive::Deadband; use evolving_state_ledger::{Frame, LedgerState, Outcome};
use invariant_flow::{tangent_project, DriftLedger, Stepper};
fn main() {
    let mut gate = Deadband::new(0.5); let mut x = vec![1.0; 16]; let mut stepper = Stepper::new(16).unwrap();
    let mut drift = DriftLedger::new(8.0).unwrap();
    let frame = Frame { budget_c: 1.0, floor_h: 0.1, deadband: 0.02, snap: 0.1, decay: 0.995 };
    let mut state = LedgerState::new(16, frame).unwrap();
    for k in 0..1000 {
        if gate.push(k, (k as f64 * 0.01).sin()).is_none() && k > 0 { continue; }
        let mut field = |x: &[f64], t: f64, out: &mut [f64]| {
            let g: Vec<f64> = x.iter().map(|xi| 0.5 - xi + t.sin() * 0.1).collect();
            tangent_project(x, &g, out).unwrap();
        }; stepper.cayley_midpoint(&mut field, &mut x, k as f64 * 0.05, 0.05).unwrap(); drift.observe(&x);
        if let Outcome::Written { .. } = state.propose(&x.iter().map(|v| v * 0.001).collect::<Vec<_>>()).unwrap() {
            let _dirty = state.take_dirty(); // recompute only these cells
        }
    }
    assert!(drift.max_abs_drift < 1e-9 && gate.receipt().verify());
    if state.check_due() { assert!(state.verify().floor_ok); }
    println!("ok drift={:.2e} events={}", drift.max_abs_drift, gate.receipt().events);
}
```
