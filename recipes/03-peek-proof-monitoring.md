# Peek-Proof Monitoring
Task: Monitor a stream / many hypotheses, peek after every observation, and stop early without inflating error.
Bricks: e-process 0.1.0 (pending-registry); seqe-guard 0.1.0 (pending-registry); proof-carrying-decision 0.1.1 (pending-registry). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: a single fixed-horizon test with no peeking (a z-test is more powerful), or unbounded/heavy-tailed data outside [0,1].
```toml
dependencies = { e-process = { git = "https://github.com/SuperInstance/e-process" }, seqe-guard = { git = "https://github.com/SuperInstance/seqe-guard" }, proof-carrying-decision = { git = "https://github.com/SuperInstance/proof-carrying-decision" } }
```
```rust
use e_process::{Alternative, EProcess, MeanTest, Monitor, Verdict};
use proof_carrying_decision::{BudgetSpec, Certificate, Interval};
use seqe_guard::{Calibrator, SeqEGuard};
fn main() {
    let mut test = MeanTest::new(0.5, Alternative::Greater).unwrap();
    let mut monitor = Monitor::new(0.05).unwrap(); let mut stopped = None;
    for (i, x) in [1.0,1.0,0.0,1.0,1.0,1.0,1.0,0.0,1.0,1.0,1.0,1.0,1.0,0.0,1.0,1.0,1.0,1.0,1.0,1.0,0.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0].iter().enumerate() {
        test.observe(*x).unwrap();
        if let Verdict::Reject { at } = monitor.observe(test.e_value()) { stopped = Some((i, at)); break; }
    }
    assert!(stopped.is_some()); let mut guard = SeqEGuard::new(0.05).unwrap();
    for &p in &[0.4, 0.001, 0.9, 0.0002, 0.003, 0.7] {
        guard.observe_p(p, Calibrator::Kappa(0.5), p <= 0.01).unwrap();
    }
    println!("true discoveries >= {}, FDP <= {:?}", guard.bound(), guard.fdp_upper_bound());
    let spec = BudgetSpec::new(100.0, 10.0, vec![8.0,6.0,5.0,4.0], vec![40.0,35.0,30.0,25.0]).unwrap();
    let alloc = spec.allocate_weights(&[4.0,2.0,1.0,1.0]).unwrap();
    let cert = Certificate::issue(&spec, &alloc, vec![Interval::new(0.8,1.2).unwrap(); 4], None);
    cert.verify(1e-9).unwrap();
    println!("ok stopped={stopped:?}");
}
```
