from typing import TypedDict, Annotated, List
from langchain_core.messages import BaseMessage
import operator

class EstadoAgente(TypedDict):
    """Estado que fluye por el grafo."""
    messages: Annotated[List[BaseMessage], operator.add]
    ticket_actual: dict
    requiere_aprobacion: bool
    aprobado: bool
    alerta_registrada: bool