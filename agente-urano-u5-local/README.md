# Agente Ambiental Urano (U5 - Local)

Agente de larga duración con LangGraph que vigila tickets de diagnóstico de hardware, consulta clima y estatus de equipos, y registra alertas con aprobación humana. Corre 100% local con Ollama.

## Requisitos
- Python 3.13 (o la versión que tengas)
- Ollama (instalar desde ollama.com)
- Modelo `llama3.2:3b` (descargar con `ollama pull llama3.2:3b`)

## Instalación
1. Clona el repositorio.
2. Crea un entorno virtual: `python -m venv .venv`
3. Actívalo: `.venv\Scripts\activate` (Windows) o `source .venv/bin/activate` (Mac/Linux)
4. Instala dependencias: `pip install -r requirements.txt`
5. Descarga el modelo: `ollama pull llama3.2:3b`
6. Ejecuta: `python main.py`

## Uso
Escribe solicitudes como:
- "Consulta el clima en Puebla"
- "Consulta el estatus del equipo EQ-0043"
- "Registra una alerta para el equipo EQ-0045 por disco duro no detectado, prioridad alta"

## Estructura
- `agente/estado.py`: esquema de estado
- `agente/herramientas.py`: 3 herramientas (clima, estatus, registrar alerta)
- `agente/grafo.py`: grafo de LangGraph con checkpointer SQLite
- `agente/guardrails.py`: validación de entradas
- `datos/auditoria.jsonl`: log de auditoría
- `HARDWARE_PLAN.md`: perfil de máquina y modelo
- `SOVEREIGNTY.md`: decisión de liberación
- `SBOM.txt`: dependencias congeladas