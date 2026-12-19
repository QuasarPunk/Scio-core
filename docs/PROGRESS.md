# Progreso · 2026-12-18

## Fase 0 completa · v0.0.1

- Inicio en rama main, sin archivos rastreados. Se conservaron las revisiones 1.0 y 2.1 en Archivos, fuera del índice. La 2.1 guía la arquitectura con Windows 11 inicial, Dorsett opcional y Hermes sujeto a validación.
- PowerShell con Git 2.52.0.windows.1 y Python 3.13.0 mediante `python`. El lanzador `py -3` informó 3.13.4.
- `python -m scio --version` devolvió Scio Core 0.0.1. La ayuda mostró status y versión. `python -m scio status` indicó fase 0 offline sin conexión implementada. En la captura se verificaron los acentos con `python -X utf8 -m scio status`.
- `python -m unittest discover -s tests -v` aprobó 4 de 4 pruebas de versión, ayuda, estado y argumento inválido. Sin bloqueos de fase 0.
- Antes del primer commit quedan por revisar privacidad de Archivos, selección de archivos y licencia.

## Fase 1 pendiente

Relevamiento preliminar local mediante CIM y Get-PSDrive. AMD Ryzen 5 4600G, 15,4 GiB de RAM visible, AMD Radeon Graphics y aproximadamente 17,7 GiB libres en C al consultar. VRAM sin dato fiable.

Revalidar recursos disponibles antes de elegir un modelo. Faltan mediciones de diálogo directo con Ollama y evaluación controlada de Hermes, incluido el contexto efectivo. No se realizaron benchmarks.
