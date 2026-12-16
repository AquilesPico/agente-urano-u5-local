import requests
from langchain_core.tools import tool
from datetime import datetime

@tool
def consultar_clima(ciudad: str) -> str:
    """Consulta el clima actual de una ciudad usando Open-Meteo (gratuito, sin llave).
    Ejemplo: consultar_clima('Puebla')"""
    ciudades = {
        "puebla": (19.04, -98.20),
        "cdmx": (19.43, -99.13),
        "monterrey": (25.67, -100.31),
        "guadalajara": (20.67, -103.35),
    }
    if ciudad.lower() not in ciudades:
        return f"No tengo coordenadas registradas para '{ciudad}'. Ciudades disponibles: Puebla, CDMX, Monterrey, Guadalajara."
    coord = ciudades[ciudad.lower()]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={coord[0]}&longitude={coord[1]}&current=temperature_2m,precipitation&timezone=America/Mexico_City"
    try:
        r = requests.get(url, timeout=5)
        data = r.json()
        temp = data["current"]["temperature_2m"]
        precip = data["current"]["precipitation"]
        return f"Clima en {ciudad}: {temp}°C, precipitación {precip}mm"
    except Exception as e:
        return f"No se pudo consultar el clima: {e}"

@tool
def consultar_estatus_equipo(equipo_id: str) -> str:
    """Consulta el estatus de un equipo por su ID (ej. EQ-0043).
    Usa una API pública de prueba."""
    try:
        r = requests.get(f"https://jsonplaceholder.typicode.com/todos/{equipo_id[-1]}", timeout=5)
        data = r.json()
        return f"Equipo {equipo_id}: estatus '{data.get('title', 'desconocido')}'"
    except Exception as e:
        return f"No se pudo consultar el estatus: {e}"

@tool
def registrar_alerta(equipo_id: str, descripcion: str, prioridad: str) -> str:
    """Registra una alerta en el archivo datos/alertas.csv (herramienta propia)."""
    from pathlib import Path
    archivo = Path("datos/alertas.csv")
    archivo.parent.mkdir(exist_ok=True)
    nueva = not archivo.exists()
    with open(archivo, "a", encoding="utf-8") as f:
        if nueva:
            f.write("fecha,equipo,descripcion,prioridad\n")
        f.write(f"{datetime.now().isoformat()},{equipo_id},{descripcion},{prioridad}\n")
    return f"Alerta registrada para {equipo_id} con prioridad {prioridad}"