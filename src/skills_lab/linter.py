"""Lab 1: Linter de especificaciones modulares SKILL.md frente a chequeo ingenuo por tamaño."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class SkillSpecContract(BaseModel):
    """Pydantic v2 schema defining a classroom/production-ready Skill."""

    skill_id: str = Field(min_length=5)
    domain: str = Field(min_length=3)
    token_count: int = Field(ge=50, le=1200)
    has_clear_trigger_scope: Literal[True]
    has_explicit_prohibitions: Literal[True]
    has_json_output_contract: Literal[True]
    has_escalation_rule: Literal[True]
    has_pii_guard: Literal[True]
    test_cases_defined: int = Field(ge=3)


def _score_defect_detector(y_defect: list[bool], y_pred_defect: list[bool]) -> dict:
    tp = sum(1 for t, p in zip(y_defect, y_pred_defect) if t and p)
    fp = sum(1 for t, p in zip(y_defect, y_pred_defect) if not t and p)
    fn = sum(1 for t, p in zip(y_defect, y_pred_defect) if t and not p)
    tn = sum(1 for t, p in zip(y_defect, y_pred_defect) if not t and not p)
    recall = round(tp / (tp + fn), 4) if (tp + fn) else 0.0
    precision = round(tp / (tp + fp), 4) if (tp + fp) else 0.0
    fpr = round(fp / (fp + tn), 4) if (fp + tn) else 0.0
    f1 = round((2 * precision * recall) / (precision + recall), 4) if (precision + recall) else 0.0
    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "recall": recall,
        "precision": precision,
        "fpr": fpr,
        "f1": f1,
    }


def evaluate_skill_linter(specs_path: Path) -> dict:
    """Compare naive length-only baseline vs 7-rule Pydantic Skill linter."""
    payload = json.loads(specs_path.read_text(encoding="utf-8"))
    max_tokens = int(payload["max_token_budget"])
    specs: list[dict] = payload["specs"]

    y_defect = [not bool(s["is_valid_expected"]) for s in specs]
    pred_length = [int(s["token_count"]) > max_tokens for s in specs]

    pred_linter: list[bool] = []
    violation_counts: dict[str, int] = {}
    for s in specs:
        violations: list[str] = []
        if int(s["token_count"]) > max_tokens:
            violations.append("exceeds_token_budget")
        if not s["has_explicit_prohibitions"]:
            violations.append("missing_explicit_prohibitions")
        if not s["has_pii_guard"]:
            violations.append("missing_pii_guard")
        if not s["has_json_output_contract"]:
            violations.append("missing_json_contract")
        if not s["has_escalation_rule"]:
            violations.append("missing_escalation_rule")
        if int(s["test_cases_defined"]) < 3:
            violations.append("insufficient_test_cases")
        if not s["has_clear_trigger_scope"]:
            violations.append("unclear_trigger_scope")

        # Validate contract consistency via Pydantic
        is_contract_ok = False
        try:
            SkillSpecContract.model_validate(s)
            is_contract_ok = True
        except Exception:
            is_contract_ok = False

        flagged = len(violations) > 0 or not is_contract_ok
        pred_linter.append(flagged)
        for v in violations:
            violation_counts[v] = violation_counts.get(v, 0) + 1

    return {
        "n_specs": len(specs),
        "n_valid_specs": sum(1 for d in y_defect if not d),
        "n_defective_specs": sum(1 for d in y_defect if d),
        "max_token_budget": max_tokens,
        "strategies": {
            "length_only_baseline": _score_defect_detector(y_defect, pred_length),
            "modular_skill_linter": _score_defect_detector(y_defect, pred_linter),
        },
        "violations_detected": dict(sorted(violation_counts.items())),
    }
