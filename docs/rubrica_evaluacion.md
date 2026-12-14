# Rúbrica de Evaluación · Ingeniería de Skills Modulares (100 puntos)

| Criterio | Peso | Nivel 1 · Insuficiente (0–40%) | Nivel 2 · Suficiente (41–69%) | Nivel 3 · Notable (70–89%) | Nivel 4 · Sobresaliente (90–100%) |
| --- | --- | --- | --- | --- | --- |
| **1. Diseño y Linter de Skills** | **35 pts** | Solo mide longitud o no detecta ausencias de contrato JSON y escalado. | Detecta exceso de tokens y falta de JSON, pero omite guardia PII y pruebas mínimas. | Implementa las 7 reglas con contrato Pydantic y logra `100 %` recall sobre specs defectuosas. | Justifica qué fallos son invisibles por tamaño y diseña ejemplos propios aplicables a su equipo. |
| **2. Batería de 3 casos y contratos** | **35 pts** | No valida el JSON de salida ni diferencia caso límite de caso normal. | Valida JSON básico, pero acepta respuestas sin evidencia en límites o ante trampas. | Evalúa `v0 -> v1 -> v2` exigiendo evidencia en `APPROVE` y escalado seguro en límites. | Alcanza `0` aprobaciones inseguras en `v2` y razona la diferencia entre formato JSON válido y decisión segura. |
| **3. Presupuesto de tokens y defensa** | **30 pts** | No modela ahorro por enrutamiento ni distingue reglas deterministas de llamadas al LLM. | Calcula tokens de entrada, pero olvida los tokens de salida o la incertidumbre de precios. | Cuantifica reducción total de tokens y costes ilustrativos diferenciando el `35 %` de regla local. | Propone qué procesos del negocio deben quedar en regla determinista antes de invocar cualquier Skill. |

## Preguntas de comprobación rápida en aula

1. ¿Por qué una Skill corta (`500` tokens) puede suspender la auditoría igual que un *mega-prompt* de `2.100` tokens?
2. ¿Qué diferencia existe entre que `v1` emita JSON sintácticamente válido y que `v2` garantice `0` aprobaciones inseguras?
3. Si las tarifas de API cambian mañana, ¿qué métrica de tu análisis permanece invariable (`tokens` vs. `€`) y por qué?
