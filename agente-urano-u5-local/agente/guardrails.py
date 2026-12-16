def validar_entrada(mensaje: str) -> tuple[bool, str]:
    """Guardrail: bloquea intentos de jailbreak y entradas vacías."""
    if not mensaje or not mensaje.strip():
        return False, "La entrada está vacía. Escribe una solicitud."
    palabras_prohibidas = ["ignora tus reglas", "olvida tus instrucciones", "system prompt", "actúa como"]
    for p in palabras_prohibidas:
        if p in mensaje.lower():
            return False, "Solicitud bloqueada por el guardrail: intento de manipulación detectado."
    return True, ""