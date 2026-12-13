"""Módulo de lógica de negocio para cálculos y progresión de entrenamiento."""


def calcular_volumen(
    series: int, repeticiones: int, peso_kg: float
) -> float:
    """Calcula el volumen total levantado en un ejercicio.

    Args:
        series: Cantidad de series realizadas.
        repeticiones: Cantidad de repeticiones por serie.
        peso_kg: Carga utilizada en kilogramos.

    Returns:
        Volumen total en kilogramos redondeado a dos decimales.
    """
    return round(series * repeticiones * peso_kg, 2)


def obtener_record_personal(sesiones: list[dict], ejercicio: str) -> float:
    """Obtiene la carga máxima registrada históricamente para un ejercicio.

    Args:
        sesiones: Lista de sesiones almacenadas en el historial.
        ejercicio: Nombre del ejercicio a consultar.

    Returns:
        Peso máximo en kilogramos o 0.0 si no existen registros previos.
    """
    ejercicio_normalizado = ejercicio.strip().lower()
    cargas = [
        float(s["peso_kg"])
        for s in sesiones
        if s["ejercicio"].strip().lower() == ejercicio_normalizado
    ]
    return max(cargas) if cargas else 0.0


def es_nuevo_record(
    sesiones: list[dict], ejercicio: str, peso_kg: float
) -> bool:
    """Determina si una carga supera el récord histórico del ejercicio.

    Args:
        sesiones: Lista de sesiones previas del historial.
        ejercicio: Nombre del ejercicio evaluado.
        peso_kg: Nueva carga levantada en kilogramos.

    Returns:
        True si la carga supera la marca máxima previa, False en caso contrario.
    """
    record_previo = obtener_record_personal(sesiones, ejercicio)
    return peso_kg > 0 and peso_kg > record_previo


def filtrar_por_ejercicio(
    sesiones: list[dict], ejercicio: str
) -> list[dict]:
    """Filtra el historial devolviendo solo las sesiones de un ejercicio.

    Args:
        sesiones: Lista completa de sesiones de entrenamiento.
        ejercicio: Nombre del ejercicio a filtrar.

    Returns:
        Sublista con las sesiones coincidentes.
    """
    ejercicio_normalizado = ejercicio.strip().lower()
    return [
        sesion
        for sesion in sesiones
        if sesion["ejercicio"].strip().lower() == ejercicio_normalizado
    ]


def obtener_ejercicios_unicos(sesiones: list[dict]) -> list[str]:
    """Obtiene la lista ordenada de ejercicios registrados sin duplicados.

    Args:
        sesiones: Lista completa de sesiones de entrenamiento.

    Returns:
        Lista ordenada alfabéticamente con los nombres únicos de ejercicios.
    """
    vistos = {}
    for sesion in sesiones:
        nombre = sesion["ejercicio"].strip()
        clave = nombre.lower()
        if clave not in vistos:
            vistos[clave] = nombre
    return sorted(vistos.values())


def resumir_por_grupo(sesiones: list[dict]) -> dict[str, dict]:
    """Agrupa sesiones, series y volumen total por grupo muscular.

    Args:
        sesiones: Lista completa de sesiones de entrenamiento.

    Returns:
        Diccionario indexado por grupo muscular con sus métricas acumuladas.
    """
    resumen: dict[str, dict] = {}
    for sesion in sesiones:
        grupo = sesion["grupo_muscular"]
        volumen = calcular_volumen(
            sesion["series"], sesion["repeticiones"], sesion["peso_kg"]
        )
        if grupo not in resumen:
            resumen[grupo] = {
                "sesiones": 0,
                "series": 0,
                "volumen_total": 0.0,
            }
        resumen[grupo]["sesiones"] += 1
        resumen[grupo]["series"] += int(sesion["series"])
        resumen[grupo]["volumen_total"] = round(
            resumen[grupo]["volumen_total"] + volumen, 2
        )
    return resumen
