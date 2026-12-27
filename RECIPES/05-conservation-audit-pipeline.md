# Conservation Audit Pipeline
Task: Audit any transform pipeline: declare the budget, run it, prove nothing leaked and price how mixed it is.
Bricks: conservation-core 0.1.3 (published); fuel-meter 0.1.0 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: the quantity is not actually conserved (creation/destruction is the point) — declare spend explicitly instead.
```toml
dependencies = { conservation-core = "0.1.3", fuel-meter = "0.1.0" }
```
```rust
use conservation_core::{entropy, Graph, Ledger}; use fuel_meter::Fuel;
fn main() {
    let mut ledger = Ledger::new(vec![("gamma".into(), 3.0), ("h".into(), 4.0)]);
    let before = ledger.snapshot(); ledger.transfer("gamma", "h", 1.5).unwrap();
    let audit = ledger.audit(&before, 1e-12); assert!(audit.conserved && audit.drift == 0.0);
    let g = Graph::cycle(64); let mut x = vec![0.0; 64]; x[0] = 64.0;
    for _ in 0..500 { g.diffuse(&mut x, 0.1); }
    assert!((x.iter().sum::<f64>() - 64.0).abs() < 1e-9);
    assert!((g.spectral_gap() - 0.0096305467).abs() < 1e-9); assert_eq!(entropy::shannon(&[1.0; 8]), 3.0);
    let mut fuel = Fuel::new(100); // audit itself is budgeted
    fuel.charge(30).unwrap(); let mut child = fuel.split(50).unwrap(); child.charge(20).unwrap();
    assert_eq!(child.finish(&mut fuel), 30);
    println!("ok gap={:.6} fuel_left={}", g.spectral_gap(), fuel.remaining());
}
```
