# SOVEREIGNTY.md

## Decisión de liberación

**Local-first.** La inferencia del modelo corre en la máquina local (Ollama en `localhost:11434`). Los datos de tickets y alertas nunca salen de la máquina. El modelo se descargó de internet una sola vez, pero no hay llamadas a APIs externas durante la operación.

## Componentes locales vs. no locales

| Componente | ¿Local? | Notas |
|---|---|---|
| Modelo de lenguaje (llama3.2:3b) | ✅ Sí | Corre en Ollama local. |
| Agente (Python + LangGraph) | ✅ Sí | Corre en la máquina. |
| Herramienta `registrar_alerta` | ✅ Sí | Escribe en `datos/alertas.csv`. |
| Herramienta `consultar_clima` | ⚠️ No | Llama a Open-Meteo (API externa). |
| Herramienta `consultar_estatus_equipo` | ⚠️ No | Llama a JSONPlaceholder (API externa). |
| Guardrail | ✅ Sí | Validación en código local. |
| Log de auditoría | ✅ Sí | Escribe en `datos/auditoria.jsonl`. |

**Conteo:** 5 de 7 componentes son locales. Los dos que no son locales (clima y estatus) son servicios externos de solo lectura que no envían datos sensibles.

## Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| Inyección de prompt | Guardrail en código (`validar_entrada`) bloquea palabras prohibidas. |
| Fuga de datos | Los datos de tickets son sintéticos; no se envían a APIs externas. |
| Acción no autorizada | El nodo de aprobación humana (simulado) pausa antes de acciones irreversibles. |
| Alucinación del modelo | El modelo 3B puede fallar en casos límite; el guardrail y las validaciones de herramientas reducen el riesgo. |

## Limitación principal

El modelo `llama3.2:3b` es menos preciso que un modelo grande (como Gemini 3.1 Flash-Lite). En pruebas, el modelo de 1B falló en tool calling; el de 3B funcionó, pero puede fallar en consultas ambiguas. Para producción se recomendaría un modelo más grande o fine-tuning.

## Decisión

**Liberar con condiciones:** el agente es apto para uso interno en Urano, con la limitación de que las herramientas de clima y estatus dependen de APIs externas. No se recomienda su uso en entornos con datos reales de clientes sin antes agregar autenticación y cifrado.