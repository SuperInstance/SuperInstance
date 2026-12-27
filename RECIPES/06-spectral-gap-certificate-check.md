# Spectral Gap Certificate Check
Task: Decide if a graph/gossip topology mixes fast enough, with a certificate a third party can re-check.
Bricks: spectral-gap 0.1.0 (published); spectral-gap-cert 0.1.2 (pending-registry, canonical certifier — certified-spectral-gap is the deprecated duplicate, do not use it); conservation-core 0.1.3 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: directed/time-varying graphs, large graphs for the exact certificate (spectral-gap-cert refuses n > 24; use spectral-gap alone there), or you only need a rough eigenvalue (a float eigensolver is less code).
```toml
dependencies = { spectral-gap = "0.1.0", spectral-gap-cert = { git = "https://github.com/SuperInstance/spectral-gap-cert" }, conservation-core = "0.1.3" }
```
```rust
use conservation_core::Graph as AuditGraph; use spectral_gap::Graph;
use spectral_gap_cert::{certify, verify, Graph as CertGraph};
fn main() {
    let edges: Vec<(usize, usize, f64)> = (0..10).map(|i| (i, (i + 1) % 10, 1.0)).collect();
    let g = Graph::from_edges(10, &edges).unwrap(); let est = g.lambda2().unwrap();
    assert!((est.theta - 0.3819660112501051).abs() < 1e-9 && est.residual < 1e-9);
    // Exact Cheeger + normalized-Laplacian enclosure; verify re-checks from the graph.
    let cg = CertGraph::cycle(20); let cert = certify(&cg).unwrap();
    println!("certified={} lambda2 in [{:.6},{:.6}] cheeger={:.3}",
        cert.certifies_connected(), cert.lambda2_lo, cert.lambda2_hi, cert.cheeger);
    assert!(verify(&cg, &cert) && cert.certifies_connected());
    assert!(cert.lambda2_lo <= 0.04894348370484647 && 0.04894348370484647 <= cert.lambda2_hi);
    assert!((AuditGraph::cycle(10).spectral_gap() - est.theta).abs() < 1e-9); // cross-check
    println!("ok lambda2={:.6}", est.theta);
}
```
