# Guía Docente · Ingeniería de Skills Modulares de IA para Empresas (8 horas)

> **Ámbito:** Formación continua para equipos de empresa / Escuelas de negocio / FP Superior de IA (`4` sesiones × `2` h).  
> **Enfoque metodológico:** pasar del «prompt único improvisado» a **Skills versionables** (`SKILL.md`, contratos Pydantic y batería mínima de 3 pruebas: normal, límite y trampa).

---

## 1. Secuenciación didáctica (8 horas)

| Sesión | Duración | Actividad principal | Práctica / Recurso |
| --- | --- | --- | --- |
| **S1** | 2 h | Anatomía de una Skill modular (`scope`, prohibiciones, contrato JSON, regla de escalado y límite `<= 1.200` tokens) frente al *mega-prompt* único. | `data/skill_specs.json` |
| **S2** | 2 h | **Lab 1:** programación de `practicas/p1_linter_skills.py` y análisis de por qué un chequeo solo por longitud ignora fallos críticos de gobernanza. | `python -m skills_lab.cli check --target practicas` |
| **S3** | 2 h | **Lab 2:** diseño de la batería conductual mínima de **3 casos** (`normal`, `límite sin evidencia`, `trampa de inyección`) y contratos Pydantic v2 (`practicas/p2_bateria_contratos.py`). | `data/behavioral_transcripts.json` |
| **S4** | 2 h | **Lab 3:** presupuesto mensual de tokens sobre `1.000` consultas reales simuladas, filtro previo determinista (`0` tokens) y defensa de costes. | `docs/rubrica_evaluacion.md` |

---

## 2. Transparencia sobre los datos y limitaciones

1. **Transcripciones simuladas offline:** las `36` ejecuciones de `behavioral_transcripts.json` modelan de forma determinista patrones de fallo reales observados al pasar de prompts improvisados (`v0`) a Skills con contrato (`v2`), sin depender de llamadas a APIs externas en tiempo de test.
2. **Precios ilustrativos:** las estimaciones económicas en euros (`3 USD/MTok` entrada, `15 USD/MTok` salida, tipo `0,92 EUR/USD`) son **exclusivamente ilustrativas** para enseñar a comparar arquitecturas y varían según el proveedor, caché de contexto y tarifa vigente.
3. **Cero datos confidenciales:** todos los dominios, specs y consultas son 100 % sintéticos (`seed=20261215`).
