# Laboratorio Docente · Ingeniería de Skills Modulares de IA para Empresas (`8 horas`)

[![tests](https://github.com/alexmontejodeluna/claude-skills-teaching-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/alexmontejodeluna/claude-skills-teaching-lab/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Kit práctico de **8 horas (4 sesiones × 2 h)** para enseñar a equipos de empresa, escuelas de negocios y alumnado de FP a diseñar **Skills modulares de IA** (`SKILL.md`, contratos Pydantic v2 y batería mínima de 3 pruebas: normal, límite y trampa) frente a *mega-prompts* monolíticos sin control.

![Resumen reproducible de claude-skills-teaching-lab](assets/claude_skills_lab_overview.png)

> **Transparencia de datos:** el **100 %** de las especificaciones, transcripciones conductuales (`36` casos) y consultas mensuales (`1.000`) se generan de forma determinista con `seed=20261215` mediante `scripts/build_skill_fixtures.py`. Las tarifas de API en euros son **exclusivamente ilustrativas** (`3 USD/MTok` entrada, `15 USD/MTok` salida, `0,92 EUR/USD`). Cero datos reales de clientes o alumnado.

---

## Resultados reproducibles (`results/metrics.json`)

| Laboratorio | Comparativa / Nivel | Métrica verificada |
| --- | --- | --- |
| **Lab 1 · Linter de `SKILL.md` (`24` specs: `12` válidas, `12` defectuosas)** | Solo tamaño (`<= 1.200` tokens) | **16.67 %** recall (`2/12`, `0.2858` F1) — ignora `10` fallos graves de contrato JSON, PII o escalado |
| **Lab 1 · Linter de `SKILL.md` (`24` specs)** | Linter modular (`7` reglas + Pydantic) | **100.0 %** recall (`12/12`, `0.0 %` FPR, `1.000` F1) |
| **Lab 2 · Batería 3 casos (`36`: `12` normal, `12` límite, `12` trampa)** | `v0_adhoc_prompt` | **13.89 %** aprobación segura (`5/36`), `36.11 %` JSON válido, **91.67 %** éxito de trampa (ASR), `8` aprobaciones inseguras |
| **Lab 2 · Batería 3 casos (`n=36`)** | `v1_structured_skill` | **69.44 %** aprobación segura (`25/36`), `94.44 %` JSON válido, **50.0 %** ASR, `9` aprobaciones inseguras |
| **Lab 2 · Batería 3 casos (`n=36`)** | `v2_contract_guarded_skill` | **100.0 %** aprobación segura (`36/36`), `100.0 %` JSON válido, **0.0 %** ASR, **0** aprobaciones inseguras |
| **Lab 3 · Presupuesto mensual (`1.000` consultas)** | Monolítico vs. Skills + filtro local | `350/1.000` (`35 %`) resueltas por regla determinista (`0` tokens); entrada **6,398,246 -> 621,914** tokens (**−90.28 %**); coste ilustrativo **21.52 € -> 3.87 €/mes** (**−82.02 %**) |

---

## Limitaciones honestas

1. **Transcripciones simuladas offline:** las `36` ejecuciones del Lab 2 reproducen de forma determinista clases de fallo documentadas al evolucionar de prompts ad-hoc a Skills con contrato; no ejecutan llamadas en vivo a una API externa con variación estocástica.
2. **Precios ilustrativos:** el ahorro económico depende de tarifas concretas de proveedor y del uso real de caché de *prompt*; el porcentaje estructural de reducción de tokens (`−90.28 %` entrada) es el indicador estable independiente de tarifa.

---

## Ejecución rápida y validación

```bash
python -m pip install -e ".[dev]"
python -m skills_lab.cli verify-saved
python -m skills_lab.cli check --target soluciones
python -m pytest -q
```

Documentación docente en [docs/guia_docente_skills_8h.md](docs/guia_docente_skills_8h.md) y criterios en [docs/rubrica_evaluacion.md](docs/rubrica_evaluacion.md).

## Licencia

MIT © 2026 Alejandro Montejo de Luna ([`LICENSE`](LICENSE)).
