"""Pruebas del Lab 3 (presupuesto), checker docente y CLI verify-saved."""

from __future__ import annotations

from pathlib import Path

from skills_lab.budget import evaluate_token_budget
from skills_lab.checker import run_checks
from skills_lab.cli import main

ROOT = Path(__file__).resolve().parents[1]


def test_modular_routing_cuts_input_tokens_and_cost() -> None:
    res = evaluate_token_budget(ROOT / "data" / "monthly_queries.json")
    assert res["n_monthly_queries"] == 1000
    assert res["rule_handled_locally"] == 350
    assert res["savings"]["input_token_reduction_pct"] > 85.0
    assert res["savings"]["illustrative_monthly_savings_eur"] > 0.0


def test_checker_and_verify_saved() -> None:
    ok_sol, items_sol = run_checks("soluciones", ROOT)
    assert ok_sol is True
    assert all(i["passed"] for i in items_sol)

    ok_prac, items_prac = run_checks("practicas", ROOT)
    assert ok_prac is False
    assert all(not i["passed"] for i in items_prac)

    assert main(["verify-saved"]) == 0
