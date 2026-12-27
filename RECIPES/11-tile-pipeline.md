# Tile Pipeline
Task: Ingest knowledge tiles through validate -> score -> dedup -> store with identity/provenance conserved.
Bricks: plato-tile-core 0.1.3 (published). Verified compile+run 2026-12-27 (verify/RESULTS.md).
When NOT to use: free-form documents with no identity/versioning, or semantic (embedding) dedup is required, not exact/Jaccard.
```toml
dependencies = { plato-tile-core = "0.1.3" }
```
```rust
use plato_tile_core::*;
fn main() {
    let mut pipe = Pipeline::new()
        .stage(Validate::default())
        .stage(Score::e2e())
        .stage(Dedup::default())
        .stage(Store::new());
    let ctx = Ctx { query: "constraint theory".into(), now: 1_700_000_000 };
    let tile = Tile::new("t1", "What is constraint theory?",
        "Geometric snapping for deterministic computation.", "constraint_theory", 0.9)
        .created_at(ctx.now); let out = pipe.run(tile, &ctx).unwrap();
    assert!(out.score > 0.0 && out.version == 1);
    println!("ok score={:.3} version={}", out.score, out.version);
}
```
