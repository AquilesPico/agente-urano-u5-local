from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage
from .estado import EstadoAgente
from .herramientas import consultar_clima, consultar_estatus_equipo, registrar_alerta
from .guardrails import validar_entrada
import sqlite3
from langchain_core.messages import ToolMessage


herramientas = [consultar_clima, consultar_estatus_equipo, registrar_alerta]

def nodo_agente(state: EstadoAgente):
    """Nodo principal: el LLM decide qué herramienta usar."""
    llm = ChatOllama(model="llama3.2:3b", temperature=0)
    llm_con_tools = llm.bind_tools(herramientas)
    respuesta = llm_con_tools.invoke(state["messages"])
    return {"messages": [respuesta]}

def nodo_herramientas(state: EstadoAgente):
    """Ejecuta la herramienta que el LLM solicitó."""
    ultimo = state["messages"][-1]
    if hasattr(ultimo, "tool_calls") and ultimo.tool_calls:
        for tc in ultimo.tool_calls:
            nombre = tc["name"]
            args = tc["args"]
            print(f"[TOOL] Llamando a: {nombre} con args: {args}")
            for h in herramientas:
                if h.name == nombre:
                    resultado = h.invoke(args)
                    return {"messages": [ToolMessage(content=str(resultado), tool_call_id=tc["id"])]}
    return {"messages": [AIMessage(content="No se llamó ninguna herramienta.")]}

def nodo_aprobacion(state: EstadoAgente):
    """Punto de aprobación humana (interrupt)."""
    # En una implementación real, aquí se usa interrupt() de LangGraph.
    # Para simplificar, simulamos la aprobación con una variable de estado.
    return {"aprobado": True, "requiere_aprobacion": False}

def decidir_siguiente(state: EstadoAgente):
    """Enrutamiento condicional."""
    ultimo = state["messages"][-1]
    if hasattr(ultimo, "tool_calls") and ultimo.tool_calls:
        return "herramientas"
    return END

def construir_grafo():
    builder = StateGraph(EstadoAgente)
    builder.add_node("agente", nodo_agente)
    builder.add_node("herramientas", nodo_herramientas)
    builder.add_node("aprobacion", nodo_aprobacion)
    builder.set_entry_point("agente")
    builder.add_conditional_edges("agente", decidir_siguiente, {"herramientas": "herramientas", END: END})
    builder.add_edge("herramientas", "agente")
    builder.add_edge("agente", "aprobacion")
    builder.add_edge("aprobacion", END)

    conn = sqlite3.connect("checkpoints.sqlite", check_same_thread=False)
    memory = SqliteSaver(conn)
    return builder.compile(checkpointer=memory)