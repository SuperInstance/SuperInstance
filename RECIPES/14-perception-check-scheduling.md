# Perception-Check Scheduling
Task: Decide when an agent should pay to look at the world: deadband skip, tell snap-check, staleness deadline, budget.
Bricks: agent-perception 0.1.0 (pending-registry); deadband-filter 0.1.0 (published); fuel-meter 0.1.0 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: looking is free (just look), or misses are catastrophic and unbounded checking is the correct policy.
```toml
dependencies = { agent-perception = { git = "https://github.com/SuperInstance/agent-perception" }, deadband-filter = "0.1.0", fuel-meter = "0.1.0" }
```
```rust
use agent_perception::{Config, Decision, Scheduler}; use deadband_filter::DeadbandFilter; use fuel_meter::Fuel;
fn main() {
    let mut sched = Scheduler::new(Config { budget_total: 100, check_cost: 1,
        deadband_half_width: 0.5, max_age: 1_000, min_interval: 10 }); let mut fuel = Fuel::new(100);
    assert!(matches!(sched.decide(0, None, false), Decision::Check(_)));
    fuel.charge(1).unwrap(); sched.record_check(0, 20.0);
    assert!(matches!(sched.decide(100, Some(20.2), false), Decision::Skip { .. })); // inside deadband
    assert!(matches!(sched.decide(200, Some(20.2), true), Decision::Check(_))); // tell fired: snap-check
    let mut gate = DeadbandFilter::new(0.5).unwrap();
    assert!(gate.push(20.0).is_report() && !gate.push(20.2).is_report());
    println!("ok checks={} fuel_left={}", sched.checks_taken(), fuel.remaining());
}
```
