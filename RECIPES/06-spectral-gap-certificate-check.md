# Spectral Gap Certificate Check
Task: Decide if a graph/gossip topology mixes fast enough, with a certificate a third party can re-check.
Bricks: spectral-gap 0.1.0 (published); certified-spectral-gap 0.1.1 (pending-registry); conservation-core 0.1.3 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: directed/time-varying graphs, or you only need a rough eigenvalue (a float eigensolver is less code).
```toml
dependencies = { spectral-gap = "0.1.0", certified-spectral-gap = { git = "https://github.com/SuperInstance/certified-spectral-gap" }, conservation-core = "0.1.3" }
```
```rust
use certified_spectral_gap::spectral_gap_certificate; use conservation_core::Graph as AuditGraph;
use spectral_gap::Graph;
fn main() {
    let edges: Vec<(usize, usize, f64)> = (0..10).map(|i| (i, (i + 1) % 10, 1.0)).collect();
    let g = Graph::from_edges(10, &edges).unwrap(); let est = g.lambda2().unwrap();
    assert!((est.theta - 0.3819660112501051).abs() < 1e-9 && est.residual < 1e-9);
    // Normalized-Laplacian enclosure + Cheeger bounds; cannot-certify is an answer.
    let n = 20; let adj: Vec<Vec<f64>> = (0..n).map(|i| (0..n).map(|j|
        if j == (i + 1) % n || i == (j + 1) % n { 1.0 } else { 0.0 }).collect()).collect();
    let cert = spectral_gap_certificate(&adj, 2000);
    println!("certified={} lambda2 in {:?} cheeger=[{:.3},{:.3}]", cert.certified_connected, cert.lambda2.interval(), cert.cheeger_lower, cert.cheeger_upper);
    assert!(cert.certified_connected);
    assert!((AuditGraph::cycle(10).spectral_gap() - est.theta).abs() < 1e-9); // cross-check
    println!("ok lambda2={:.6}", est.theta);
}
```
