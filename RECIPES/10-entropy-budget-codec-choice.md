# Entropy-Budget Codec Choice
Task: Choose a codec by measured redundancy against an honest entropy estimate that refuses when data is too thin.
Bricks: entropy-codec 0.1.3 (published); entropy-estimators 0.1.1 (pending-registry); harmonic-entropy 0.1.0 (pending-registry). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: streaming/unknown distribution (estimate goes stale), or a standard format (zstd) is required for interop.
```toml
dependencies = { entropy-codec = "0.1.3", entropy-estimators = { git = "https://github.com/SuperInstance/entropy-estimators" }, harmonic-entropy = { git = "https://github.com/SuperInstance/harmonic-entropy" } }
```
```rust
use entropy_codec::rank;
use entropy_estimators::{shannon_honest, Estimate}; use harmonic_entropy::estimate_all;
fn main() {
    let text = "the quick brown fox jumps over the lazy dog. ".repeat(50); let data = text.as_bytes();
    let ranked = rank(data);
    let best = ranked.iter().min_by(|a, b| a.redundancy0.partial_cmp(&b.redundancy0).unwrap()).unwrap();
    println!("best={} L={:.3} H0={:.3} R0={:+.3}", best.codec, best.bits_per_symbol, best.h0, best.redundancy0);
    match shannon_honest(data) { // refuses when n < 5*support instead of printing fiction
        Estimate::Value { bits, .. } => println!("honest H={bits:.3} bits"),
        other => println!("honest estimator: {other:?} (collect more data)"),
    }
    let mut counts = [0u64; 256];
    for b in data { counts[*b as usize] += 1; }
    let nz: Vec<u64> = counts.into_iter().filter(|c| *c > 0).collect(); let e = estimate_all(&nz).unwrap();
    println!("ok harmonic={:.3} plug-in={:.3}", e.harmonic, e.plug_in);
}
```
