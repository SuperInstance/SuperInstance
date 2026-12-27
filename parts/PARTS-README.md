# PARTS.jsonl — the parts catalog a minimal agent loads first

One terse JSON line per part (~50 tokens): what it is, what goes in, what
comes out, whether to use it. Built for a greenhorn agent that cannot read
778 READMEs: load this file, pick a `canonical` part, check
`ready_for_agent`, then read that one crate's docs.

**Canonical location:** `SuperInstance/superinstance` `parts/` (flagship,
self-bootstrapping entry point). `SuperInstance/synergy-brainstorming`
carries an identical mirror plus the working notes. Generate once, copy
identical files to both; never hand-edit either copy.

## Schema

| field | meaning |
|---|---|
| `id` | crate name (crates.io), or repo name if `src:"github"` |
| `role` | ≤5-word role from the crate description; `unknown` = placeholder/thin description, not invented |
| `in` / `out` | conservative domain-level input/output; `per-docs`/`unknown` when not inferable |
| `alloc` | `zero-dep?`/`streaming?` if claimed in the description, else `unknown` (not measured) |
| `status` | `canonical` (pick this one) · `experimental` (inspect repo/tests first) · `deprecated` (superseded duplicate; never deleted, just not chosen) |
| `replaces` | for non-canonical duplicates: the id to use instead; `null` otherwise |
| `when_NOT_to_use` | real sentence for top-60 canonical, every RECIPES brick, and stiff/autograd neighbours (greenhorn fix 2026-12-27; 106 lines); compact code otherwise: `dup:use-<id>...`, `placeholder-desc:inspect-first`, `unstamped:inspect-first`, `outside-role` |
| `ready_for_agent` | `true` only if `scripts/maturity_stamp.py` **executed** forbid-unsafe + zero-dep + `cargo test --doc` checks and all passed (see `MATURITY.md`/`maturity.json`). `false` usually means *unstamped/unknown*, not failed |
| `repo` | only when not `SuperInstance/<id>` |
| `src` | only `"github"` = unpublished, git/path dependency only; absence = crates.io |

## How status is decided (deterministic, in `scripts/generate_parts.py`)

- Source: crates.io crates owned by SuperInstance (user_id resolved from the
  login, paginated, 1.1 s polite delay) + GitHub repo metadata via `gh`
  (archived flags) + GitHub-only parts (duplicate-resolution and recipe/contract bricks) pre-publish.
- Duplicate clusters: strong signals only — near-identical informative
  descriptions with similar names, same-repo duplicate publishes, or
  `-vN` generations. Siblings that differ in their distinguishing token
  (forge-code/forge-image, quilt-zin/zout) are **not** duplicates.
  Placeholder descriptions never cluster. Losers are `deprecated` with a
  `replaces` pointer to the ultimate winner. No repo is ever deleted.
- `canonical`: informative description + repository + (≥2 published
  versions or maturity score ≥9 from downloads/versions/docs/version), or
  a manual resolution below. Everything else published is `experimental`.

## Manual duplicate resolutions (inspected 2026-12-27)

- **spectral-gap** (published, canonical estimator: Lanczos λ₂ + residual
  certificate) vs **spectral-gap-cert** (unpublished, experimental;
  canonical certifier of the cert pair — `tests/known_spectra.rs`,
  CHANGELOG, `docs/SYNERGY.md`, exact Cheeger enumeration) vs
  **certified-spectral-gap** (deprecated → spectral-gap-cert; single-file,
  no tests dir, despite `#![forbid(unsafe_code)]`).
- **flux-vm-core** (canonical, recipe 12) vs **flux-vm-v3**: different
  VMs (profiled constraint VM vs stack VM), not duplicates; cluster
  similarity wrongly deprecated flux-vm-core, manual override 2026-12-27.
- **e-process** (unpublished, canonical: multi-module, invariant/
  simulation/readme tests, proving-ground example) vs **anytime-valid**
  (deprecated → e-process; single-file, no tests dir, despite
  `#![forbid(unsafe_code)]`).

## Regenerate

Synergy-brainstorming (bundle at repo root):

```bash
python3 scripts/maturity_stamp.py --top 20   # executed checks -> maturity.json/MATURITY.md
python3 scripts/generate_parts.py            # crates.io + gh -> PARTS.jsonl (merges ready flags)
```

Superinstance (bundle under `parts/`, scripts at repo root `scripts/`):

```bash
python3 scripts/maturity_stamp.py --top 20 --parts parts/PARTS.jsonl --out-json parts/maturity.json --out-md parts/MATURITY.md --crates-cache parts/.parts-crates-cache.json
python3 scripts/generate_parts.py --out parts/PARTS.jsonl --maturity parts/maturity.json --crates-cache parts/.parts-crates-cache.json --github-cache parts/.parts-github-cache.json
```

Then copy the six bundle files identically to the other repo and push both.
Caches (`.parts-*-cache.json`) are not committed; `PARTS_USE_CACHE=1`
makes reruns cheap. Maturity selection: top-20 canonical by downloads/versions + the 20
contract crates (45 stamped, 16 ready_for_agent at 2026-12-27 landing). It does **not** build 778 crates;
unstamped is not unready.

MIT. Public by default; the push history is the timestamp.

Lane A2 2026-12-27 (appended): stamp slice +24 canonical (113 stamped), ready_for_agent 27 -> 35 (fir-filter, interval-tree-rs, graph-search-rs, huffman-entropy, spectral-est, symplectic-opt, decision-tree-rs, wave-conservation: forbid-unsafe + zero-dep + doctest + CONTRACT.md). Real when_NOT_to_use +168 (218 -> 386). Contract cards +16 in flagship contracts/ (the 8 ready parts that lacked cards, plus the 8 newly ready).

Lane B2 2026-12-27 (appended): stamped 137 (was 113; +24 newly stamped canonical), ready_for_agent 48 (was 35). Real when_NOT_to_use 414 (was 386; +28 outside-role replaced, quilt parts skipped pending Casey). Contract cards +9 in flagship contracts/ (bwt-compress, convex-hull-rs, cuda-assembler, freecps-core, penrose-memory, plato-lab-guard, rigid-body, ternary-lattice, ternary-graph). Synergy: near-miss routing in each card names the neighbouring part that wins, so COMBINATIONS handoffs can cite CONTRACT.md instead of source.

Catalog-next 2026-12-27 (appended): stamped 173 (was 137; +36 canonical by downloads, Thor), ready_for_agent 52 (was 48; plato-deadband, plato-tile-search, ternary-replay, ternary-flux). Real when_NOT_to_use 524 (was 414; +110 generic replaced from crates.io descriptions, placeholder-desc left generic, quilt skipped). Contract cards +10 in flagship contracts/ completing the ready set lacking a card (arithmetic-code, compress-huffman-rs, fair-shake, graph-coloring-rs, plato-deploy-policy, tack-and-tell, ternary-consensus, token-stream, tool-judge, triple-snap); fair-shake/tack-and-tell/tool-judge/triple-snap gained CONTRACT.md upstream, bumps enqueued with the sequencer. Parts 781 -> 789 on regen (sequencer publishes joined).
