# Safe Multi-Agent Delegation
Task: Delegate a shared budget to sub-agents so retries, partitions and late completions cannot double-spend.
Bricks: escrow-budget 0.1.0 (pending-registry); escrow-crdt 0.1.1 (pending-registry); conservation-core 0.1.3 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: one process/one writer with no retries or partitions (a plain counter is cheaper), or Byzantine agents (needs signatures).
```toml
dependencies = { escrow-budget = { git = "https://github.com/SuperInstance/escrow-budget" }, escrow-crdt = { git = "https://github.com/SuperInstance/escrow-crdt" }, conservation-core = "0.1.3" }
```
```rust
use conservation_core::{Law, Ledger as AuditLedger}; use escrow_budget::Ledger; use escrow_crdt::EscrowCounter;
fn main() {
    let mut ledger = Ledger::new(10_000, "root"); ledger.register_agent("alice").unwrap();
    ledger.register_agent("bob").unwrap();
    let grant = ledger.reserve("root", "alice", 4_000, "report-job", 0, "fx:report", "k-root").unwrap();
    ledger.dispatch(grant).unwrap();
    let research = ledger.sub_reserve(grant, "bob", 1_500, "fx:research", "k-bob").unwrap();
    ledger.dispatch(research).unwrap(); ledger.settle(research, 1_120).unwrap();
    ledger.settle(grant, 900).unwrap(); assert_eq!(ledger.spent(), 2_020); ledger.verify_invariants().unwrap();
    // Partition side: replicas spend only rights they hold, merge later.
    let (mut a, mut b) = (EscrowCounter::new(&[60, 40], 0), EscrowCounter::new(&[60, 40], 1));
    a.try_spend(60).unwrap(); b.try_spend(40).unwrap(); a.merge(&b).unwrap();
    assert_eq!(a.total_spent(), 100); assert!(a.audit().holds());
    // Independent audit reading: gamma + H = C.
    let mut audit = AuditLedger::new(vec![("spent".into(), 2020.0), ("held".into(), 7980.0)]);
    let before = audit.snapshot(); audit.transfer("held", "spent", 0.0).unwrap();
    assert!(audit.audit(&before, 1e-12).conserved && Law::new(2020.0, 7980.0).holds(2020.0, 7980.0, 1e-12));
    println!("ok spent={}", ledger.spent());
}
```
