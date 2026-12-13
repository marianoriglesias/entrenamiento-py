"""Módulo de interfaz de usuario en consola con Rich y Questionary."""

from datetime import date

import questionary
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from progresion import calcular_volumen

GRUPOS_MUSCULARES = [
    "Pecho",
    "Espalda",
    "Piernas",
    "Hombros",
    "Brazos",
    "Core",
]

console = Console()


def _validar_texto_no_vacio(valor: str) -> bool | str:
    """Valida que el texto ingresado no esté vacío."""
    if valor.strip():
        return True
    return "El campo no puede estar vacío."


def _validar_entero_positivo(valor: str) -> bool | str:
    """Valida que la entrada sea un número entero mayor a cero."""
    if valor.isdigit() and int(valor) > 0:
        return True
    return "Ingresá un número entero mayor a 0."


def _validar_peso(valor: str) -> bool | str:
    """Valida que el peso sea un número válido mayor o igual a cero."""
    try:
        numero = float(valor.replace(",", "."))
        if numero >= 0:
            return True
        return "El peso no puede ser negativo."
    except ValueError:
        return "Ingresá un valor numérico válido (ej: 75 o 82.5)."


def mostrar_banner() -> None:
    """Muestra el encabezado principal de la aplicación en consola."""
    titulo = (
        "[bold cyan]GESTOR DE RUTINAS Y PROGRESIÓN[/bold cyan]\n"
        "[dim]Seguimiento de cargas, volumen y récords personales[/dim]"
    )
    console.print(Panel(titulo, expand=False, border_style="cyan"))


def mostrar_menu_principal() -> str:
    """Despliega el menú interactivo y devuelve la opción elegida.

    Returns:
        Texto de la opción seleccionada por el usuario.
    """
    opciones = [
        "Registrar nueva sesión",
        "Ver historial completo",
        "Ver progresión y PR por ejercicio",
        "Ver resumen por grupo muscular",
        "Salir",
    ]
    seleccion = questionary.select(
        "¿Qué querés hacer?", choices=opciones
    ).ask()
    return seleccion if seleccion is not None else "Salir"


def pedir_datos_sesion() -> dict | None:
    """Solicita y valida por consola los datos de una nueva sesión.

    Returns:
        Diccionario con los datos de la sesión o None si se cancela.
    """
    grupo = questionary.select(
        "Seleccioná el grupo muscular:", choices=GRUPOS_MUSCULARES
    ).ask()
    if grupo is None:
        return None

    ejercicio = questionary.text(
        "Nombre del ejercicio:", validate=_validar_texto_no_vacio
    ).ask()
    if ejercicio is None:
        return None

    series_txt = questionary.text(
        "Cantidad de series:", validate=_validar_entero_positivo
    ).ask()
    if series_txt is None:
        return None

    reps_txt = questionary.text(
        "Repeticiones por serie:", validate=_validar_entero_positivo
    ).ask()
    if reps_txt is None:
        return None

    peso_txt = questionary.text(
        "Peso utilizado en kg (0 si es peso corporal):",
        validate=_validar_peso,
    ).ask()
    if peso_txt is None:
        return None

    nombre_limpio = ejercicio.strip()
    nombre_formateado = nombre_limpio[0].upper() + nombre_limpio[1:]

    return {
        "fecha": date.today().isoformat(),
        "grupo_muscular": grupo,
        "ejercicio": nombre_formateado,
        "series": int(series_txt),
        "repeticiones": int(reps_txt),
        "peso_kg": round(float(peso_txt.replace(",", ".")), 2),
    }


def seleccionar_ejercicio(ejercicios: list[str]) -> str | None:
    """Permite elegir un ejercicio existente desde una lista interactiva.

    Args:
        ejercicios: Lista de nombres únicos de ejercicios registrados.

    Returns:
        Nombre del ejercicio elegido o None si se cancela.
    """
    if not ejercicios:
        return None
    return questionary.select(
        "Seleccioná el ejercicio a consultar:", choices=ejercicios
    ).ask()


def mostrar_alerta_record(ejercicio: str, peso_kg: float) -> None:
    """Muestra un aviso destacado cuando se supera un récord personal.

    Args:
        ejercicio: Nombre del ejercicio donde se logró la marca.
        peso_kg: Nuevo peso máximo alcanzado en kilogramos.
    """
    mensaje = (
        f"[bold green]¡NUEVO RÉCORD PERSONAL (PR)![/bold green]\n"
        f"Ejercicio: [bold]{ejercicio}[/bold] — Carga: "
        f"[bold yellow]{peso_kg:.1f} kg[/bold yellow]"
    )
    console.print(Panel(mensaje, border_style="green"))


def mostrar_tabla_sesiones(
    sesiones: list[dict], titulo: str = "Historial de Entrenamientos"
) -> None:
    """Muestra una tabla formateada con las sesiones de entrenamiento.

    Args:
        sesiones: Lista de sesiones a renderizar.
        titulo: Título encabezado de la tabla.
    """
    if not sesiones:
        console.print("[yellow]No hay sesiones registradas aún.[/yellow]")
        return

    tabla = Table(title=titulo, show_lines=True)
    tabla.add_column("Fecha", style="cyan", justify="center")
    tabla.add_column("Grupo", style="magenta")
    tabla.add_column("Ejercicio", style="bold white")
    tabla.add_column("Series", justify="right")
    tabla.add_column("Reps", justify="right")
    tabla.add_column("Peso (kg)", style="green", justify="right")
    tabla.add_column("Volumen (kg)", style="yellow", justify="right")

    for sesion in sesiones:
        volumen = calcular_volumen(
            sesion["series"], sesion["repeticiones"], sesion["peso_kg"]
        )
        tabla.add_row(
            sesion["fecha"],
            sesion["grupo_muscular"],
            sesion["ejercicio"],
            str(sesion["series"]),
            str(sesion["repeticiones"]),
            f"{sesion['peso_kg']:.1f}",
            f"{volumen:.1f}",
        )

    console.print(tabla)


def mostrar_resumen_grupos(resumen: dict[str, dict]) -> None:
    """Muestra una tabla con las métricas acumuladas por grupo muscular.

    Args:
        resumen: Diccionario agrupado generado por resumir_por_grupo.
    """
    if not resumen:
        console.print("[yellow]No hay datos para resumir.[/yellow]")
        return

    tabla = Table(title="Resumen por Grupo Muscular", show_lines=True)
    tabla.add_column("Grupo Muscular", style="bold cyan")
    tabla.add_column("Sesiones", justify="right")
    tabla.add_column("Series Totales", justify="right")
    tabla.add_column("Volumen Total (kg)", style="green", justify="right")

    for grupo, datos in sorted(resumen.items()):
        tabla.add_row(
            grupo,
            str(datos["sesiones"]),
            str(datos["series"]),
            f"{datos['volumen_total']:.1f}",
        )

    console.print(tabla)


def mostrar_mensaje(texto: str, estilo: str = "cyan") -> None:
    """Imprime un mensaje simple con formato en consola.

    Args:
        texto: Contenido del mensaje a mostrar.
        estilo: Color o estilo de Rich aplicado al texto.
    """
    console.print(f"[{estilo}]{texto}[/{estilo}]")
    