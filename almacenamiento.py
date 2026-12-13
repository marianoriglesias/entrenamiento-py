"""Módulo de persistencia para gestionar sesiones de entrenamiento en JSON."""

import json
from pathlib import Path

RUTA_DATOS = Path("datos") / "entrenamientos.json"


def asegurar_archivo_datos(ruta: Path = RUTA_DATOS) -> None:
    """Crea la carpeta y el archivo JSON inicial si todavía no existen.

    Args:
        ruta: Ruta del archivo JSON donde se almacenan las sesiones.
    """
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if not ruta.exists():
        ruta.write_text("[]", encoding="utf-8")


def cargar_sesiones(ruta: Path = RUTA_DATOS) -> list[dict]:
    """Lee y devuelve la lista de sesiones guardadas en el archivo JSON.

    Args:
        ruta: Ruta del archivo JSON a leer.

    Returns:
        Lista de diccionarios con los registros de entrenamiento.
    """
    asegurar_archivo_datos(ruta)
    try:
        contenido = ruta.read_text(encoding="utf-8")
        datos = json.loads(contenido)
        return datos if isinstance(datos, list) else []
    except json.JSONDecodeError:
        return []


def guardar_sesiones(sesiones: list[dict], ruta: Path = RUTA_DATOS) -> None:
    """Guarda la lista completa de sesiones en el archivo JSON.

    Args:
        sesiones: Lista de diccionarios con las sesiones de entrenamiento.
        ruta: Ruta del archivo JSON donde se escribirán los datos.
    """
    asegurar_archivo_datos(ruta)
    contenido = json.dumps(sesiones, indent=4, ensure_ascii=False)
    ruta.write_text(contenido, encoding="utf-8")


def agregar_sesion(nueva_sesion: dict, ruta: Path = RUTA_DATOS) -> None:
    """Agrega una nueva sesión al historial existente y guarda los cambios.

    Args:
        nueva_sesion: Diccionario con los datos de la sesión a registrar.
        ruta: Ruta del archivo JSON de destino.
    """
    sesiones = cargar_sesiones(ruta)
    sesiones.append(nueva_sesion)
    guardar_sesiones(sesiones, ruta)