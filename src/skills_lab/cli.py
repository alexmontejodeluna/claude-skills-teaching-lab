"""CLI reproducible para claude-skills-teaching-lab."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from skills_lab.budget import evaluate_token_budget
from skills_lab.charts import render_overview_chart
from skills_lab.checker import run_checks
from skills_lab.harness import evaluate_behavioral_harness
from skills_lab.linter import evaluate_skill_linter

ROOT = Path(__file__).resolve().parents[2]
RESULTS_PATH = ROOT / "results" / "metrics.json"
CHART_PATH = ROOT / "assets" / "claude_skills_lab_overview.png"


def compute_all_metrics(root: Path = ROOT) -> dict:
    d_dir = root / "data"
    return {
        "workshop": "Ingeniería de Skills Modulares de IA para Empresas (8 horas)",
        "synthetic_disclaimer": "100% synthetic specs, simulated transcripts, and illustrative reference API pricing (seed=20261215).",
        "lab1_linter": evaluate_skill_linter(d_dir / "skill_specs.json"),
        "lab2_harness": evaluate_behavioral_harness(d_dir / "behavioral_transcripts.json"),
        "lab3_budget": evaluate_token_budget(d_dir / "monthly_queries.json"),
    }


def cmd_build_fixtures(_: argparse.Namespace) -> int:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from scripts.build_skill_fixtures import build_all

    print(json.dumps(build_all(), indent=2, ensure_ascii=False))
    return 0


def cmd_run_benchmark(_: argparse.Namespace) -> int:
    metrics = compute_all_metrics(ROOT)
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    render_overview_chart(metrics, CHART_PATH)
    print(f"Saved metrics -> {RESULTS_PATH}")
    print(f"Saved chart   -> {CHART_PATH}")
    return 0


def cmd_verify_saved(_: argparse.Namespace) -> int:
    if not RESULTS_PATH.exists():
        print(f"Missing saved benchmark file: {RESULTS_PATH}", file=sys.stderr)
        return 1
    saved = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    fresh = compute_all_metrics(ROOT)
    if saved != fresh:
        print("MISMATCH between results/metrics.json and fresh execution!", file=sys.stderr)
        return 1
    print("OK: saved deterministic metrics match fresh execution 100%.")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    ok, items = run_checks(args.target, ROOT)
    passed_count = sum(1 for r in items if r["passed"])
    for item in items:
        print(f"[{'PASS' if item['passed'] else 'FAIL'}] {item['lab']}: {item['detail']}")
    print(f"Summary ({args.target}): {passed_count}/{len(items)} PASS")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="skills-lab", description="Claude & Modular AI Skills Teaching Lab CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build-fixtures")
    sub.add_parser("run-benchmark")
    sub.add_parser("verify-saved")
    p_chk = sub.add_parser("check")
    p_chk.add_argument("--target", choices=["practicas", "soluciones"], required=True)

    args = parser.parse_args(argv)
    if args.command == "build-fixtures":
        return cmd_build_fixtures(args)
    if args.command == "run-benchmark":
        return cmd_run_benchmark(args)
    if args.command == "verify-saved":
        return cmd_verify_saved(args)
    if args.command == "check":
        return cmd_check(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
