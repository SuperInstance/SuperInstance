# Exact Compression & Telemetry
Task: Send telemetry only on real change, price its entropy honestly, and compress with a measured-redundancy codec.
Bricks: harmonic-entropy 0.1.0 (pending-registry); entropy-codec 0.1.3 (published); deadband-filter 0.1.0 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: already-compressed/encrypted bytes (entropy ~8 bits/byte, nothing to win) or lossy summaries are acceptable.
```toml
dependencies = { harmonic-entropy = { git = "https://github.com/SuperInstance/harmonic-entropy" }, entropy-codec = "0.1.3", deadband-filter = "0.1.0" }
```
```rust
use deadband_filter::DeadbandFilter;
use entropy_codec::{rank, Codec, Huffman}; use harmonic_entropy::estimate_all;
fn main() {
    let mut gate = DeadbandFilter::new(0.5).unwrap().with_max_silence(100);
    let sent: Vec<f64> = [10.0, 10.2, 10.4, 10.9, 11.0, 12.0].into_iter()
        .filter(|v| gate.push(*v).is_report()).collect();
    assert_eq!(sent, vec![10.0, 10.9, 12.0]); // receiver error bounded by width
    let counts = [412u64, 268, 171, 96, 53]; let e = estimate_all(&counts).unwrap();
    println!("harmonic {:.4} plug-in {:.4} miller-madow {:.4}", e.harmonic, e.plug_in, e.miller_madow);
    let data = b"abracadabra abracadabra abracadabra";
    for r in rank(data) { println!("{:15} L={:.3} H0={:.3} R0={:+.3}", r.codec, r.bits_per_symbol, r.h0, r.redundancy0); }
    assert_eq!(Huffman.decode(&Huffman.encode(data)).unwrap(), data); // exact round-trip
    println!("ok sent={sent:?}");
}
```
