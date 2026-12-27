# Snap-Sampled Sensor Loop
Task: Sample a sensor on boundary crossings under a hard budget instead of polling on a fixed clock.
Bricks: sensor-geometry 0.1.1 (pending-registry); deadband-filter 0.1.0 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: offline interpolation/reconstruction is the product, or noise sigma > delta/3 (snap becomes an outlier magnet).
```toml
dependencies = { sensor-geometry = { git = "https://github.com/SuperInstance/sensor-geometry" }, deadband-filter = "0.1.0" }
```
```rust
use deadband_filter::DeadbandFilter;
use sensor_geometry::{SampleOutcome, SnapSampler};
fn main() {
    let mut sampler = SnapSampler::new(0.1, 0.02, 1_000).unwrap(); // quantum, confirm, budget
    let mut gate = DeadbandFilter::new(0.05).unwrap(); let mut snapped = 0; let mut sent = 0;
    for k in 0..10_000 {
        let v = (k as f64 * 0.001).sin();
        if matches!(sampler.observe(v), SampleOutcome::Snapped(_)) {
            snapped += 1;
            if gate.push(v).is_report() { sent += 1; }
        }
    }
    let hint = sampler.next_sample_hint(1.0, 0.05); // seconds to next boundary: sleep, don't poll
    assert!(snapped > 0 && sent <= snapped);
    println!("ok snapped={snapped} sent={sent} hint={hint:?}");
}
```
