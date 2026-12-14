"""Solución docente · Práctica 2."""

from __future__ import annotations

from pathlib import Path

from skills_lab.harness import evaluate_behavioral_harness


def run_contract_suite(transcripts_path: Path) -> dict:
    return evaluate_behavioral_harness(transcripts_path)
