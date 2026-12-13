"""Punto de entrada principal del Gestor de Rutinas y Progresión."""

from almacenamiento import agregar_sesion, cargar_sesiones
from interfaz import (
    mostrar_alerta_record,
    mostrar_banner,
    mostrar_mensaje,
    mostrar_menu_principal,
    mostrar_resumen_grupos,
    mostrar_tabla_sesiones,
    pedir_datos_sesion,
    seleccionar_ejercicio,
)
from progresion import (
    es_nuevo_record,
    filtrar_por_ejercicio,
    obtener_ejercicios_unicos,
    obtener_record_personal,
    resumir_por_grupo,
)


def manejar_registro_sesion() -> None:
    """Gestiona el alta de una sesión y verifica récords personales."""
    nueva_sesion = pedir_datos_sesion()
    if nueva_sesion is None:
        mostrar_mensaje("Registro cancelado.", "yellow")
        return

    sesiones_previas = cargar_sesiones()
    supero_record = es_nuevo_record(
        sesiones_previas,
        nueva_sesion["ejercicio"],
        nueva_sesion["peso_kg"],
    )
    agregar_sesion(nueva_sesion)
    mostrar_mensaje("Sesión registrada correctamente.", "green")

    if supero_record:
        mostrar_alerta_record(
            nueva_sesion["ejercicio"], nueva_sesion["peso_kg"]
        )


def manejar_consulta_ejercicio() -> None:
    """Muestra el historial y récord personal de un ejercicio elegido."""
    sesiones = cargar_sesiones()
    ejercicios = obtener_ejercicios_unicos(sesiones)
    if not ejercicios:
        mostrar_mensaje("Todavía no hay ejercicios cargados.", "yellow")
        return

    elegido = seleccionar_ejercicio(ejercicios)
    if elegido is None:
        return

    historial_ejercicio = filtrar_por_ejercicio(sesiones, elegido)
    record = obtener_record_personal(sesiones, elegido)
    titulo = f"Progresión: {elegido} (PR histórico: {record:.1f} kg)"
    mostrar_tabla_sesiones(historial_ejercicio, titulo=titulo)


def ejecutar() -> None:
    """Ejecuta el bucle principal de navegación de la aplicación."""
    mostrar_banner()

    while True:
        opcion = mostrar_menu_principal()

        if opcion == "Registrar nueva sesión":
            manejar_registro_sesion()
        elif opcion == "Ver historial completo":
            mostrar_tabla_sesiones(cargar_sesiones())
        elif opcion == "Ver progresión y PR por ejercicio":
            manejar_consulta_ejercicio()
        elif opcion == "Ver resumen por grupo muscular":
            resumen = resumir_por_grupo(cargar_sesiones())
            mostrar_resumen_grupos(resumen)
        elif opcion == "Salir":
            mostrar_mensaje("¡Buen entrenamiento! Hasta la próxima.", "cyan")
            break


if __name__ == "__main__":
    ejecutar()
    