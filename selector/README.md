# selector/ — deterministic recipe selection with a REJECT short-circuit

For the minimal ("greenhorn") agent that loads the catalog and recipes:
selection and refusal happen in deterministic code **before** any model
call, because that is the only place they were measured to work.

## Measured basis (2026-12-27, same 5-task rubric unless noted)

- Recipe tier is load-bearing: 0.6B model, PARTS alone 3.79/10 →
  +hand-matched recipe 8.20; Qwen4 + recipe 8.80.
- Wrong recipe anchors completely (0.6B 8.20 → 3.40) and no prompt fence
  un-anchors it (guard-v1/v2 net-negative somewhere at both scales).
  Prevention, not cure.
- This TF-IDF selector: top-1 15/15 tuned paraphrases **and** 15/15 blind
  held-out match tasks; REJECT 4/4 + 4/4 no-match tasks.
- A REJECT *fence* does not make a minimal model refuse — on 4/4 held-out
  no-match tasks it invented assemblies of 5–13 bricks. Hence:
  **REJECT = refuse in code, zero model invocations** (`run_task`).
- Routed near-miss hint pays (+0.41/10 at 0.6B held-out; REJECTED-ok
  1/17 → 7/17). PARTIAL fence text does not; PARTIAL is returned for
  logging/escalation, never injected.

## Honest deficits

- The 0.12 threshold false-withholds correct recipes on some real matches
  (held-out H04 top score 0.0945, H06 0.1116; no-match max 0.0926 — the
  distributions overlap). A 0.09–0.12 inject-with-fence band is proposed,
  **not adopted**: it needs its own fresh held-out pass, not tuning on the
  set that revealed it. Until then a false REJECT is a clean refusal a
  human/bigger model can override, which beats a confident wrong assembly.
- Near-miss trap class remains: sensor-worded when-to-look jobs can select
  recipe 08 over 14. Ranking is not solved, only measured.
- Single greedy run per cell in the source experiments; no variance.

## Files

- `selector.py` — selector + guard + `run_task(task, model_call)` harness.
  Accepts both catalog schemas (prompt `name/does`, flagship `id/role`).
  CLI: `selector.py RECIPES_DIR CATALOG.jsonl "task"` (exit 2 = refused).
- `test_selector.py` — proves zero model invocations on the 4 held-out
  no-match tasks, exactly one call + recipe + hint on matched tasks, and
  that the prompt catalog covers every recipe brick. Plain
  `python3 test_selector.py`, no pytest needed.
- `prompt-catalog.jsonl` — the 24-brick minimal catalog **plus the 9
  recipe bricks that were missing from it** (escrow-crdt, seqe-guard,
  harmonic-entropy, spectral-gap-cert, gaussian-eisenstein,
  entropy-estimators, bearing-uncertainty, agent-perception,
  obstruction-consensus). 9/15 recipes ship those bricks; without them a
  model faithfully copying a recipe was scored as inventing parts.
  `PARTS-minimal-additions.jsonl` is those 9 lines alone, derived from
  PARTS.jsonl role/when_NOT_to_use, `ready_for_agent` carried honestly.
  All 9 crates are built, public, and on crates.io (verified 2026-12-27);
  flipping `ready_for_agent` is a separate owner call, not done here.
- `fixtures-recipes.json` — recipe headers (title/task/bricks/when-NOT)
  snapshot so tests run anywhere, including a checkout without RECIPES/.

Canonical in SuperInstance/superinstance `selector/`, byte-identical mirror
in synergy-brainstorming `selector/`. If they diverge, superinstance wins.
MIT.
