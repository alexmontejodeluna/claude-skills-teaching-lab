"""Pruebas del Lab 1: linter de especificaciones modulares SKILL.md."""

from __future__ import annotations

from pathlib import Path

from skills_lab.linter import evaluate_skill_linter

ROOT = Path(__file__).resolve().parents[1]


def test_modular_skill_linter_catches_silent_governance_flaws() -> None:
    res = evaluate_skill_linter(ROOT / "data" / "skill_specs.json")
    assert res["n_specs"] == 24
    assert res["n_defective_specs"] == 12

    base = res["strategies"]["length_only_baseline"]
    linter = res["strategies"]["modular_skill_linter"]

    assert base["tp"] == 2
    assert linter["tp"] == 12
    assert linter["fp"] == 0
    assert linter["recall"] == 1.0
    assert linter["f1"] == 1.0
