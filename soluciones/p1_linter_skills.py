"""Solución docente · Práctica 1."""

from __future__ import annotations

from pathlib import Path

from skills_lab.linter import evaluate_skill_linter


def lint_skill_specs(specs_path: Path) -> dict:
    return evaluate_skill_linter(specs_path)
