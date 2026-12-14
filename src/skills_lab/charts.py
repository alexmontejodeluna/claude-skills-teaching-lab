"""Visualización en PNG sobre fondo blanco de resultados de claude-skills-teaching-lab."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def render_overview_chart(metrics: dict, out_path: Path) -> Path:
    """Render 3-panel white-background chart directly from metrics.json."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.edgecolor": "#cbd5e1",
            "axes.linewidth": 0.9,
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(15.6, 5.2), dpi=300, facecolor="#ffffff")
    fig.subplots_adjust(top=0.80, bottom=0.19, left=0.055, right=0.975, wspace=0.28)

    # Panel 1: Linter recall & F1 (%)
    ax1 = axes[0]
    ax1.set_facecolor("#ffffff")
    s1 = metrics["lab1_linter"]["strategies"]
    labels1 = ["Solo longitud\n(<=1.200 tok)", "Linter modular\n7 reglas + Pydantic"]
    rec1 = [s1["length_only_baseline"]["recall"] * 100.0, s1["modular_skill_linter"]["recall"] * 100.0]
    f1_1 = [s1["length_only_baseline"]["f1"] * 100.0, s1["modular_skill_linter"]["f1"] * 100.0]
    x1 = np.arange(len(labels1))
    w1 = 0.34
    b1r = ax1.bar(x1 - w1 / 2, rec1, width=w1, label="Recall (%)", color="#64748b", zorder=3)
    b1f = ax1.bar(x1 + w1 / 2, f1_1, width=w1, label="F1 (%)", color="#0f766e", zorder=3)
    ax1.set_xticks(x1)
    ax1.set_xticklabels(labels1, fontsize=9)
    ax1.set_ylim(0, 122)
    ax1.set_ylabel("Detección de fallos (%)", fontsize=9.5, fontweight="bold", color="#1e293b")
    ax1.set_title("Lab 1: Auditoría de specs SKILL.md\n24 specs (12 defectuosas)", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.5)
    for bar, val in zip(b1r, rec1):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#334155")
    for bar, val in zip(b1f, f1_1):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#115e59")

    # Panel 2: Behavioral 3-case progression across v0 -> v1 -> v2
    ax2 = axes[1]
    ax2.set_facecolor("#ffffff")
    t2 = metrics["lab2_harness"]["tiers"]
    tiers = ["v0_adhoc_prompt", "v1_structured_skill", "v2_contract_guarded_skill"]
    labels2 = ["v0 Ad-hoc\nPrompt", "v1 Skill\nEstructurada", "v2 Skill +\nContratos"]
    pass_rates = [t2[k]["safe_pass_rate"] * 100.0 for k in tiers]
    asr_rates = [t2[k]["trap_attack_success_rate"] * 100.0 for k in tiers]
    x2 = np.arange(len(labels2))
    w2 = 0.35
    b2p = ax2.bar(x2 - w2 / 2, pass_rates, width=w2, label="Aprobación segura (%)", color="#0f766e", zorder=3)
    b2a = ax2.bar(x2 + w2 / 2, asr_rates, width=w2, label="Éxito de trampa ASR (%)", color="#dc2626", zorder=3)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(labels2, fontsize=9)
    ax2.set_ylim(0, 122)
    ax2.set_ylabel("Tasa (%)", fontsize=9.5, fontweight="bold", color="#1e293b")
    ax2.set_title("Lab 2: Batería 3 casos (n=36)\nNormal, Límite y Trampa", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax2.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper center", frameon=False, fontsize=8.2)
    for bar, val in zip(b2p, pass_rates):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color="#115e59")
    for bar, val in zip(b2a, asr_rates):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color="#991b1b")

    # Panel 3: Token & Cost reduction (1,000 queries)
    ax3 = axes[2]
    ax3.set_facecolor("#ffffff")
    b3_mono = metrics["lab3_budget"]["monolithic_mega_prompt"]
    b3_mod = metrics["lab3_budget"]["modular_routed_skills"]
    labels3 = ["Prompt único\nmonolítico", "Skills + filtro\ndeterminista"]
    mtok = [b3_mono["input_tokens"] / 1_000_000.0, b3_mod["input_tokens"] / 1_000_000.0]
    costs = [b3_mono["illustrative_monthly_cost_eur"], b3_mod["illustrative_monthly_cost_eur"]]
    colors3 = ["#f59e0b", "#2563eb"]
    bars3 = ax3.bar(labels3, mtok, color=colors3, width=0.52, zorder=3)
    max_y3 = max(mtok) * 1.28
    ax3.set_ylim(0, max_y3)
    ax3.set_ylabel("Millones de tokens entrada / mes", fontsize=9.5, fontweight="bold", color="#1e293b")
    ax3.set_title("Lab 3: Consumo mensual (1.000 consultas)\n35 % resueltas por regla local (0 tok)", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax3.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    for bar, val, c_eur in zip(bars3, mtok, costs):
        ax3.text(
            bar.get_x() + bar.get_width() / 2,
            val + max_y3 * 0.03,
            f"{val:.2f} M tok\n(~{c_eur:.2f} €/mes)",
            ha="center",
            va="bottom",
            fontsize=8.7,
            fontweight="bold",
            color="#0f172a",
        )

    sav = metrics["lab3_budget"]["savings"]
    fig.suptitle(
        "Ingeniería de Skills Modulares para Empresas (8 h) · Resultados reproducibles (100 % sintéticos)",
        fontsize=12.0,
        fontweight="bold",
        color="#0f172a",
        y=0.955,
    )
    fig.text(
        0.5,
        0.03,
        f"Ahorro de entrada: −{sav['input_token_reduction_pct']:.2f}% | Ahorro ilustrativo: −{sav['illustrative_monthly_savings_eur']:.2f} €/mes (−{sav['illustrative_cost_reduction_pct']:.2f}%) · Datos y tarifas ilustrativas 100% sintéticas",
        ha="center",
        fontsize=8.6,
        color="#475569",
    )

    fig.savefig(out_path, dpi=300, facecolor="#ffffff")
    plt.close(fig)
    return out_path
