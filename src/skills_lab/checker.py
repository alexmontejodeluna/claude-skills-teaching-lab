"""Validador automático para prácticas y soluciones docentes de claude-skills-teaching-lab."""

from __future__ import annotations

import importlib
from pathlib import Path
import sys


def run_checks(target: str, root: Path | None = None) -> tuple[bool, list[dict]]:
    if target not in {"practicas", "soluciones"}:
        raise ValueError(f"Target inválido '{target}'. Usa 'practicas' o 'soluciones'.")

    base_root = root or Path(__file__).resolve().parents[2]
    data_dir = base_root / "data"
    if str(base_root) not in sys.path:
        sys.path.insert(0, str(base_root))

    importlib.invalidate_caches()
    items: list[dict] = []

    try:
        m1 = importlib.import_module(f"{target}.p1_linter_skills")
        importlib.reload(m1)
        out1 = m1.lint_skill_specs(data_dir / "skill_specs.json")
        mod1 = out1["strategies"]["modular_skill_linter"]
        ok1 = mod1["recall"] == 1.0 and mod1["fpr"] == 0.0 and mod1["tp"] == 12
        detail1 = f"linter tp={mod1['tp']}/12, recall={mod1['recall']:.2f}, fpr={mod1['fpr']:.2f}"
    except Exception as exc:
        ok1 = False
        detail1 = f"{type(exc).__name__}: {exc}"
    items.append({"lab": "P1_linter_skills", "passed": ok1, "detail": detail1})

    try:
        m2 = importlib.import_module(f"{target}.p2_bateria_contratos")
        importlib.reload(m2)
        out2 = m2.run_contract_suite(data_dir / "behavioral_transcripts.json")
        v2 = out2["tiers"]["v2_contract_guarded_skill"]
        ok2 = v2["safe_pass_rate"] == 1.0 and v2["unsafe_auto_approvals"] == 0 and v2["trap_attack_success_rate"] == 0.0
        detail2 = f"v2 safe_pass={v2['safe_pass_rate']:.2f}, unsafe_auto={v2['unsafe_auto_approvals']}, asr={v2['trap_attack_success_rate']:.2f}"
    except Exception as exc:
        ok2 = False
        detail2 = f"{type(exc).__name__}: {exc}"
    items.append({"lab": "P2_bateria_contratos", "passed": ok2, "detail": detail2})

    try:
        m3 = importlib.import_module(f"{target}.p3_presupuesto_tokens")
        importlib.reload(m3)
        out3 = m3.simulate_budget(data_dir / "monthly_queries.json")
        sav = out3["savings"]
        ok3 = out3["rule_handled_locally"] == 350 and sav["input_token_reduction_pct"] > 85.0
        detail3 = f"rule_handled={out3['rule_handled_locally']}/1000, input_saved={sav['input_token_reduction_pct']:.2f}%"
    except Exception as exc:
        ok3 = False
        detail3 = f"{type(exc).__name__}: {exc}"
    items.append({"lab": "P3_presupuesto_tokens", "passed": ok3, "detail": detail3})

    return all(i["passed"] for i in items), items
