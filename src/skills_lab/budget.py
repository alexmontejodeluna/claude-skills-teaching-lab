"""Lab 3: Simulador de presupuesto de tokens y costes ilustrativos (monolítico vs Skills)."""

from __future__ import annotations

import json
from pathlib import Path


def evaluate_token_budget(queries_path: Path) -> dict:
    """Compare monolithic mega-prompt vs domain-routed modular Skills + deterministic rule gate."""
    payload = json.loads(queries_path.read_text(encoding="utf-8"))
    pricing = payload["illustrative_pricing_usd_per_mtok"]
    usd_in = float(pricing["input"])
    usd_out = float(pricing["output"])
    eur_per_usd = float(pricing["eur_per_usd"])
    queries: list[dict] = payload["queries"]

    mono_in_tokens = 0
    mono_out_tokens = 0
    mod_in_tokens = 0
    mod_out_tokens = 0
    rule_handled = 0
    llm_routed = 0

    for q in queries:
        mono_in_tokens += int(q["monolith_input_tokens"])
        mono_out_tokens += int(q["monolith_output_tokens"])
        if q["can_handle_by_deterministic_rule"]:
            rule_handled += 1
        else:
            llm_routed += 1
            mod_in_tokens += int(q["skill_input_tokens"])
            mod_out_tokens += int(q["skill_output_tokens"])

    def cost_eur(in_tok: int, out_tok: int) -> float:
        usd = (in_tok / 1_000_000.0) * usd_in + (out_tok / 1_000_000.0) * usd_out
        return round(usd * eur_per_usd, 2)

    mono_total = mono_in_tokens + mono_out_tokens
    mod_total = mod_in_tokens + mod_out_tokens
    mono_cost = cost_eur(mono_in_tokens, mono_out_tokens)
    mod_cost = cost_eur(mod_in_tokens, mod_out_tokens)

    in_reduction_pct = round(((mono_in_tokens - mod_in_tokens) / mono_in_tokens) * 100.0, 2)
    total_reduction_pct = round(((mono_total - mod_total) / mono_total) * 100.0, 2)
    cost_savings_eur = round(mono_cost - mod_cost, 2)
    cost_reduction_pct = round((cost_savings_eur / mono_cost) * 100.0, 2)

    return {
        "n_monthly_queries": len(queries),
        "rule_handled_locally": rule_handled,
        "llm_routed_to_single_skill": llm_routed,
        "illustrative_pricing_note": "Reference rates ($3/MTok in, $15/MTok out, 0.92 EUR/USD) are illustrative only.",
        "monolithic_mega_prompt": {
            "input_tokens": mono_in_tokens,
            "output_tokens": mono_out_tokens,
            "total_tokens": mono_total,
            "avg_input_tokens_per_query": round(mono_in_tokens / len(queries), 1),
            "illustrative_monthly_cost_eur": mono_cost,
        },
        "modular_routed_skills": {
            "input_tokens": mod_in_tokens,
            "output_tokens": mod_out_tokens,
            "total_tokens": mod_total,
            "avg_input_tokens_per_query_overall": round(mod_in_tokens / len(queries), 1),
            "avg_input_tokens_per_llm_call": round(mod_in_tokens / llm_routed, 1),
            "illustrative_monthly_cost_eur": mod_cost,
        },
        "savings": {
            "input_token_reduction_pct": in_reduction_pct,
            "total_token_reduction_pct": total_reduction_pct,
            "illustrative_monthly_savings_eur": cost_savings_eur,
            "illustrative_cost_reduction_pct": cost_reduction_pct,
        },
    }
