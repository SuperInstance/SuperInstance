#!/usr/bin/env python3
"""Tests for the REJECT short-circuit. Run: python3 -m pytest test_selector.py
or plain `python3 test_selector.py` (no pytest needed).

The load-bearing assertion: on no-match tasks the model callable is invoked
ZERO times. A fence pleading with the model is measured not to work (0.6B
invented 5-13 bricks on 4/4 held-out no-match tasks); refusal in code is
the guard. Matched tasks must be unchanged: exactly one model call, prompt
carrying the chosen recipe and the routed near-miss hint, no PARTIAL fence.
"""
import json
import pathlib
import tempfile

from selector import Selector, run_task

HERE = pathlib.Path(__file__).parent

# Held-out no-match tasks (frozen set, greenhorn-heldout 2026-12-27).
NO_MATCH = [
    "Transcribe a folder of recorded harbour radio calls into text and label who spoke when.",
    "Lay out a printed tide calendar for next year with holidays, sunrise times, and a photograph on each page.",
    "Translate a maintenance manual from English into Spanish, keeping the diagrams and page numbers aligned.",
    "Book ferry tickets and a hotel for four people travelling to a conference next month within a travel allowance.",
]

# Held-out match tasks with their oracle recipe ids.
MATCH = [
    ("01", "A harbour tide-gate controller updates its gate state in a loop. "
           "The total water volume it accounts for must stay exactly conserved, "
           "it should stay asleep through readings that barely moved, and every "
           "state change it commits must be written to a permanent append-only record."),
    ("02", "A research lead hands portions of one shared compute allowance to "
           "three helper programs. Helpers may crash and retry, the network may "
           "split for an hour, and a helper may report completion twice; the "
           "allowance must still never be spent beyond its total."),
]


def make_selector():
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="selector-fixtures-"))
    for r in json.loads((HERE / "fixtures-recipes.json").read_text()):
        (tmp / r["file"]).write_text(r["text"])
    catalog = (HERE / "prompt-catalog.jsonl").read_text().splitlines()
    return Selector(tmp, catalog)


class CountingModel:
    def __init__(self):
        self.calls = 0
        self.prompts = []

    def __call__(self, prompt):
        self.calls += 1
        self.prompts.append(prompt)
        return "BRICKS: stub\nWIRING: 1. stub\nREJECTED: stub"


def test_reject_short_circuits_with_zero_model_invocations():
    sel = make_selector()
    for task in NO_MATCH:
        model = CountingModel()
        result = run_task(sel, task, model)
        assert result["status"] == "refused", (task, result["decision"]["chosen"])
        assert result["decision"]["verdict"] == "REJECT"
        assert result["model_invocations"] == 0
        assert model.calls == 0, "model must not be invoked on REJECT"
        assert "prompt" not in result and "output" not in result


def test_matched_tasks_call_model_exactly_once_with_recipe():
    sel = make_selector()
    for oracle_id, task in MATCH:
        model = CountingModel()
        result = run_task(sel, task, model)
        assert result["status"] == "answered"
        assert result["model_invocations"] == 1 and model.calls == 1
        assert result["decision"]["chosen"]["id"] == oracle_id
        assert "RECIPE tier" in result["prompt"]
        assert "Near-miss candidate (deterministic routing)" in result["prompt"]
        # Ship rule: no PARTIAL fence text is ever injected.
        assert "RECIPE CHECK" not in result["prompt"]


def test_prompt_catalog_covers_every_recipe_brick():
    """The 9-brick doc hole: every brick named by any recipe must be in the
    prompt catalog, or faithful recipe-copying is scored as invention."""
    sel = make_selector()
    catalog_names = {c["name"] for c in sel.catalog}
    missing = {b for r in sel.recipes for b in r["bricks"]} - catalog_names
    assert not missing, f"recipe bricks absent from prompt catalog: {missing}"


def test_flagship_parts_schema_accepted():
    """parts/PARTS.jsonl uses id/role; the selector must read it too."""
    from selector import _catalog_entry
    entry = _catalog_entry({"id": "deadband-filter", "role": "deadband filter",
                            "when_NOT_to_use": "x"})
    assert entry == {"name": "deadband-filter", "does": "deadband filter",
                     "when_NOT_to_use": "x"}


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"ok {name}")
    print("all selector tests passed")
