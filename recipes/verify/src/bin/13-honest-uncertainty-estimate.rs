use bearing_uncertainty::{analyze, Bearing, Verdict}; use e_process::ConfidenceSequence;
fn main() {
    let bearings = [
        Bearing::new([-50.0, 0.0], (100f64).atan2(50.0), 0.001),
        Bearing::new([50.0, 0.0], (100f64).atan2(-50.0), 0.001),
    ]; let report = analyze(&bearings, 5.0); assert_eq!(report.verdict, Verdict::WellConditioned);
    let single = analyze(&bearings[..1], 5.0); // one bearing: range is unknowable
    assert_eq!(single.verdict, Verdict::RangeUnobservable); assert!(single.estimate.is_none());
    let mut cs = ConfidenceSequence::new(0.05).unwrap(); let mut interval = cs.update(1.0).unwrap();
    for x in [1.0, 0.0, 1.0, 1.0, 1.0, 0.0, 1.0, 1.0] { interval = cs.update(x).unwrap(); }
    println!("ok verdict={:?} cs=[{:.3},{:.3}]", report.verdict, interval.lower, interval.upper);
}
