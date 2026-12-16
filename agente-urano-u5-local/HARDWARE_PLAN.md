# HARDWARE_PLAN.md

## Perfil de la máquina

| Componente | Valor |
|---|---|
| CPU | Intel(R) Core(TM) i5-3570 CPU @ 3.40GHz   3.80 GHz |
| RAM | 12.0 GB |
| GPU/NPU | Intel(R) HD Graphics (32 MB) |
| Sistema operativo | Windows 10 pro |
| Python | 3.15.3 |
| Ollama | 0.40.22 |


## Modelo elegido

| Parámetro | Valor |
|---|---|
| Modelo | `llama3.2:3b` |
| Tamaño en disco | ~2.0 GB |
| Precisión | Cuantizado (Q4_K_M, incluido en Ollama) |
| Runtime | Ollama (servidor local en `http://localhost:11434`) |
| Dispositivo | CPU |

## Estimación de memoria

- Modelo `llama3.2:3b` en RAM: ~3-4 GB.
- Agente (Python + LangGraph): ~200 MB.
- Total estimado: ~4 GB de RAM.
- RAM disponible en esta máquina: 11.9 GB
- **Conclusión:** el modelo cabe en la RAM disponible. No se necesita nube.

## Opción en la nube (si no cupiera)

Si la RAM disponible fuera menor a 4 GB, se recomendaría usar Gemini 3.1 Flash-Lite vía API (como en la U4) o un modelo más pequeño (`llama3.2:1b`, ~1.3 GB).