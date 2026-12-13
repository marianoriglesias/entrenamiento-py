# Gestor de Rutinas y Progresión de Entrenamiento

Aplicación de consola desarrollada en Python para registrar sesiones de entrenamiento de fuerza, calcular el volumen total levantado, consultar el historial filtrado y detectar automáticamente nuevos récords personales (PR) por ejercicio.

## Funcionalidades principales

- **Registro de sesiones:** Carga de grupo muscular, ejercicio, series, repeticiones y peso utilizado con validación de entradas.
- **Detección automática de récords (PR):** Compara cada nueva carga contra el máximo histórico registrado para ese ejercicio y emite una alerta visual si se supera la marca.
- **Historial completo y por ejercicio:** Visualización tabular de todas las sesiones o filtradas por un ejercicio específico junto con su récord histórico.
- **Resumen por grupo muscular:** Agrupación de cantidad de sesiones, series totales y volumen acumulado (`series × repeticiones × peso`).
- **Persistencia local:** Almacenamiento automático en formato JSON con recuperación segura ante archivos inexistentes o vacíos.

## Estructura del proyecto

```text
gestor_entrenamiento/
├── .gitignore               # Exclusión de entorno virtual y archivos temporales
├── README.md                # Documentación general del proyecto
├── requirements.txt         # Dependencias externas del entorno virtual
├── main.py                  # Punto de entrada y flujo principal de menús
├── almacenamiento.py        # Lectura y escritura de sesiones en JSON
├── progresion.py            # Lógica de negocio, cálculo de volumen y detección de PR
├── interfaz.py              # Menús interactivos y tablas en consola
└── datos/
    └── entrenamientos.json  # Historial persistente de sesiones