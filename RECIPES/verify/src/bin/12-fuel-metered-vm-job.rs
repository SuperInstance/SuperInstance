use flux_vm_core::{run, Instr, Op, Profile}; use fuel_meter::Fuel;
fn main() {
    let mut fuel = Fuel::new(1_000);
    let mut job = fuel.split(100).unwrap(); // job can never spend the parent's reserve
    let program = [Instr::push(40.0), Instr::push(2.0), Instr::op(Op::Add),
        Instr::push(0.0), Instr::push(100.0), Instr::op(Op::Validate),
        Instr::op(Op::Assert), Instr::op(Op::Halt)];
    job.charge(program.len() as u64).unwrap(); // charge before work, atomic
    let out = run(&program, &[], Profile::MINI).unwrap(); assert_eq!(out.violations, 0);
    let refunded = job.finish(&mut fuel); assert_eq!(fuel.remaining(), 1_000 - program.len() as u64);
    println!("ok refunded={refunded} remaining={}", fuel.remaining());
}
