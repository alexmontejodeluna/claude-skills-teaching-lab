"""Solución docente · Práctica 3."""

from __future__ import annotations

from pathlib import Path

from skills_lab.budget import evaluate_token_budget


def simulate_budget(queries_path: Path) -> dict:
    return evaluate_token_budget(queries_path)
