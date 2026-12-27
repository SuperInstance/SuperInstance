# Standards — contract & Lego studs

Flagship mirror of the standards in SuperInstance/synergy-brainstorming
`STANDARDS.md` (working notes live there; this is the entry point).
Generator: `scripts/generate_contract.py`.

## CONTRACT.md standard (2026-12-27, Casey greenhorn blueprint #2)

Every canonical crate ships a `CONTRACT.md` at repo root: the whole deal on
one screen (~250 tokens of prose; the signature list is as long as the API
is). A greenhorn — human or agent — reads it instead of the source.

Required, in order:

1. **Example** — ~5 lines, copy-paste, and compile-verified: the identical
   code lives in `examples/contract_example.rs`, so `cargo test` proves it.
   An example that does not compile is a defect, not documentation.
2. **Public signatures** — exact, extracted from `src/` (pub items, impl
   methods, trait methods, pub fields), never paraphrased from memory.
3. **Refusals / errors** — every `Refusal`/`Error` variant named; if there is
   no such enum, say so and state the `Option`/`Result`/panic behaviour.
4. **Invariants guaranteed** — only what tests pin; unproven claims labelled
   or deleted (README standard applies).
5. **When NOT to use** — the neighbouring tool that wins, named. A contract
   that cannot say no is marketing.

Generate with `scripts/generate_contract.py <crate-dir> --meta meta.json
--write --example-file`; hand sections (example/invariants/when-not) come
from the meta file or are preserved from the existing CONTRACT.md on
regeneration. Regenerate + re-verify the example on every API change;
a stale contract is worse than none.

## LEGO STUDS standard (2026-12-27, Casey greenhorn blueprint #3)

Crates compose like bricks only if the studs match. The studs:

- **Refusal over panic.** Fallible operations return
  `Result<T, Refusal>` (or the crate's named `Error`) whose variants name
  the failing field — never silently repair, never `panic!`/`assert!`/
  `unwrap` on caller input in library paths. Panics are for programmer
  errors inside the crate, documented as such. Where a panicking
  constructor already ships, add an additive `try_*`/`Result` variant;
  do not break the old signature to fix it.
- **Flat slices.** Numeric kernels take `&[f64]` in, `&mut [f64]` out,
  plus caller-owned scratch where workspace is needed — no hidden
  allocation in the hot path, no `Vec<Vec<f64>>` matrices at the seam.
  Length mismatch is a `Refusal`, not an index panic.
- **Verify hook.** Every constraint-bearing crate exposes
  `max_constraint_error(...) -> f64` (0.0 = invariant holds; infinity =
  refused/malformed input) and/or
  `verify_invariants() -> Result<Report, Refusal>`. One scalar a caller
  can assert on in a pipeline, log, or gate — the same name everywhere.
- **`#![forbid(unsafe_code)]`** unless unsafe is the point; then it is
  isolated, commented, and the exception is named in CONTRACT.md.

Retrofit rule: additive only (new variants, new hooks, the forbid attr).
Anything breaking or expensive is flagged in a synergy note table with
the cost named, not smuggled into a patch release.
