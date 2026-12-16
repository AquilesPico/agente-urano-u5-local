import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from agente.grafo import construir_grafo
from agente.guardrails import validar_entrada
import json
from datetime import datetime

load_dotenv()

def log_auditoria(entrada, herramienta, respuesta):
    with open("datos/auditoria.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "timestamp": datetime.now().isoformat(),
            "entrada": entrada,
            "herramienta": herramienta,
            "respuesta": respuesta
        }, ensure_ascii=False) + "\n")

def main():
    grafo = construir_grafo()
    config = {"configurable": {"thread_id": "prueba-1"}}

    print("=== Agente Ambiental Urano ===")
    print("Escribe tu solicitud (o 'salir' para terminar):")

    while True:
        entrada = input("\n> ")
        if entrada.lower() == "salir":
            break

        valido, error = validar_entrada(entrada)
        if not valido:
            print(f"[GUARDRAIL] {error}")
            continue

        resultado = grafo.invoke(
            {"messages": [HumanMessage(content=entrada)], "ticket_actual": {}, "requiere_aprobacion": False, "aprobado": False, "alerta_registrada": False},
            config=config
        )
        contenido = resultado['messages'][-1].content
        if isinstance(contenido, list):
            partes = []
            for b in contenido:
                if isinstance(b, dict):
                    if "text" in b:
                        partes.append(b["text"])
                elif hasattr(b, "text"):
                    partes.append(b.text)
                elif isinstance(b, str):
                    partes.append(b)
            texto = " ".join(partes).strip()
        else:
            texto = str(contenido)
        print("DEBUG RAW:", repr(resultado['messages'][-1].content))
        # Extraer la herramienta llamada (si la hay)
        herramienta = "ninguna"
        for msg in resultado['messages']:
            if hasattr(msg, "tool_calls") and msg.tool_calls:
                herramienta = msg.tool_calls[0]["name"]
                break

        log_auditoria(entrada, herramienta, texto)
        print(f"\n[AGENTE] {texto}")

if __name__ == "__main__":
    main()
