# Progreso · 2026-12-21

## Fase 0 completa · v0.0.1

- Inicio en rama main, sin archivos rastreados. Se conservaron las revisiones 1.0 y 2.1 en Archivos, fuera del índice. La 2.1 guía la arquitectura con Windows 11 inicial, Dorsett opcional y Hermes sujeto a validación.
- PowerShell con Git 2.52.0.windows.1 y Python 3.13.0 mediante `python`. El lanzador `py -3` informó 3.13.4.
- `python -m scio --version` devolvió Scio Core 0.0.1. La ayuda mostró status y versión. `python -m scio status` indicó fase 0 offline sin conexión implementada. En la captura se verificaron los acentos con `python -X utf8 -m scio status`.
- `python -m unittest discover -s tests -v` aprobó 4 de 4 pruebas de versión, ayuda, estado y argumento inválido. Sin bloqueos de fase 0.
- Antes del primer commit quedan por revisar privacidad de Archivos, selección de archivos y licencia.

## Relevamiento de fase 0

Relevamiento preliminar local mediante CIM y Get-PSDrive. AMD Ryzen 5 4600G, 15,4 GiB de RAM visible, AMD Radeon Graphics y aproximadamente 17,7 GiB libres en C al consultar. VRAM sin dato fiable.

## Fase 1A · v0.1.0-alpha.1 · 2026-12-18

Se partió del commit f49091d en main con ambos documentos fundacionales ya rastreados. La CLI incluye chat y el adaptador local. Pasaron las 4 pruebas iniciales y luego las 15 pruebas offline. El titular autorizó el modelo instalado `qwen3.5:4b` (Q4_K_M). Las 15 pruebas volvieron a pasar con ese tag fijo.

**Validación técnica 1A completa con observaciones.** El [ensayo real](FIRST-DIALOGUE.md) dio diez respuestas en 66,79 s tras una presentación en frío de 23,58 s. Generación de unos 4,65 tokens/s en caliente, contexto 4096, inferencia por CPU y 0 bytes de VRAM. CPU global media del ensayo principal 61,8 % y RAM disponible mínima 2,70 GiB. El reinicio funcionó. Falló la pregunta ambigua sobre Orión y acertó en un control explícito posterior. El resumen añadió una valoración y la presentación excedió la longitud solicitada. Desconexión y timeout se probaron con dobles. Hermes sigue pendiente para 1B.

## Fase 1B.1 · 2026-12-21

Se preservó 1A y su versión. Pasaron las 15 pruebas offline y el chat real respondió a 4096. La [evaluación](HERMES-FEASIBILITY.md) llegó a 32768 efectivos con 3,55 GiB libres de mínimo. Se postergó Hermes por recursos. 1B.2 pendiente de margen a 65536 y autorización.
