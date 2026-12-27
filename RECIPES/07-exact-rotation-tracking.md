# Exact Rotation Tracking
Task: Track heading/tilt with zero norm drift using exact integer rotors (overflow is a typed error, not silent drift).
Bricks: sensor-geometry 0.1.1 (pending-registry); gaussian-eisenstein 0.1.1 (pending-registry). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: you need arbitrary float angles at sensor rate (exact rotors buy determinism, not accuracy), or full SO(3) quaternions.
```toml
dependencies = { sensor-geometry = { git = "https://github.com/SuperInstance/sensor-geometry" }, gaussian-eisenstein = { git = "https://github.com/SuperInstance/gaussian-eisenstein" } }
```
```rust
use gaussian_eisenstein::Gaussian;
use sensor_geometry::{Rotor, TiltIntegrator};
fn main() {
    let step = Rotor::new(3, 4, 5).unwrap(); // exact 3-4-5 rotor, norm 1 by construction
    let mut tilt = TiltIntegrator::new();
    for _ in 0..100_000 { if tilt.integrate(step).is_err() { tilt.rebase(1_000_000).unwrap(); tilt.integrate(step).unwrap(); } }
    let angle = tilt.orientation().angle_f64(); assert!(angle.is_finite());
    // The integer side: norms multiply exactly, factors multiply back.
    let z = Gaussian::new(65, 0); let factors = z.factorize();
    let back = factors.iter().fold(Gaussian::new(1, 0), |acc, f| acc.mul(*f));
    assert_eq!(back.norm(), z.norm()); assert!(factors.iter().all(|f| f.is_prime()));
    println!("ok angle={angle:.6} steps={} rebases={} factors={factors:?}", tilt.steps(), tilt.rebases());
}
```
