# Consensus Obstruction Check
Task: Measure whether disagreement is a real cycle (no scores explain it) before running a consensus protocol.
Bricks: obstruction-consensus 0.1.0 (pending-registry); spectral-gap 0.1.0 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: disagreement is just noise/lag (gossip will converge), or you need Byzantine agreement, not a measurement.
```toml
dependencies = { obstruction-consensus = { git = "https://github.com/SuperInstance/obstruction-consensus" }, spectral-gap = "0.1.0" }
```
```rust
use obstruction_consensus::*; use spectral_gap::Graph;
fn main() {
    let edges = [ // rock-paper-scissors: A>B, B>C, C>A
        Edge { i: 0, j: 1, flow: 1.0, weight: 1.0 },
        Edge { i: 1, j: 2, flow: 1.0, weight: 1.0 },
        Edge { i: 2, j: 0, flow: 1.0, weight: 1.0 },
    ]; let obs = measure(3, &edges).unwrap();
    assert!((obs.obstruction_fraction() - 1.0).abs() < 1e-12); // pure cycle: protocol cannot fix this
    let g = Graph::from_edges(3, &[(0, 1, 1.0), (1, 2, 1.0), (2, 0, 1.0)]).unwrap();
    let est = g.lambda2().unwrap(); // topology mixes fine; the values are the problem
    assert!(est.theta > 0.0);
    println!("ok obstruction={:.3} lambda2={:.3}", obs.obstruction_fraction(), est.theta);
}
```
