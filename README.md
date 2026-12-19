# Scio Core · v0.1.0-alpha.1

Scio es un proyecto de QuasarPunk para reunir el contexto disperso entre archivos, proyectos, agenda y correo bajo el control del usuario. El prototipo incluye chat de texto con Ollama local. Se completó el ensayo local de diez turnos con observaciones de calidad. Ayuda, versión, estado y pruebas funcionan sin Ollama.

## Probar desde la raíz en PowerShell

Se necesita Python 3.11 o superior con su biblioteca estándar. El anfitrión inicial es Windows 11. No hace falta instalar el paquete ni conectar una Raspberry Pi.

```powershell
python --version
python -m scio --version
python -m scio --help
python -m scio status
python -m unittest discover -s tests -v
```

## Preparación manual del chat

Instalar [Ollama para Windows](https://ollama.com/download/windows) si falta y abrirlo. Verificar espacio para el modelo (aproximadamente 3,3 GB), caché y temporales. Comprobar que el puerto solo escuche en loopback. Si aparece una dirección abierta o falta el servicio, detenerse antes de usarlo.

```powershell
Get-PSDrive -PSProvider FileSystem
Get-NetTCPConnection -State Listen -LocalPort 11434
ollama --version
ollama list
```

El único tag admitido es `qwen3.5:4b`. Verificar que ya esté instalado localmente con `ollama list` y revisar `ollama show qwen3.5:4b`. El ensayo usó Q4_K_M. Si falta, detenerse.

```powershell
python -X utf8 -m scio chat --once "Hola, Scio. Presentate en dos frases en español."
ollama ps
python -X utf8 -m scio chat
```

Usar `:reset` para borrar el historial local y `:salir` para terminar. Evitar secretos, especialmente en argumentos que guarda el shell. Ver [ensayo y medidas](docs/FIRST-DIALOGUE.md).

## Mapa del repositorio

- `scio/` contiene el paquete y `tests/` verifica la CLI.
- `pyproject.toml` define los metadatos. [config.example.toml](config.example.toml) muestra valores de referencia que la CLI no lee.
- `Archivos/` conserva las fuentes fundacionales. Revisar privacidad antes de publicar o agregar al índice.
- `docs/` reúne [arquitectura](docs/ARCHITECTURE.md), [identidad](docs/IDENTITY.md), [seguridad](docs/SECURITY.md) y [desarrollo](docs/DEVELOPMENT.md).
- Consultar [progreso](docs/PROGRESS.md), [fases](docs/ROADMAP.md), [cambios](CHANGELOG.md) y [guía para agentes](AGENTS.md).

Tras validar el diálogo local en 1A, la fase 1B evaluará Hermes Agent externo según la [decisión propuesta](docs/adr/0001-agent-runtime.md). Scio conservará sus datos y permisos.

Licencia pendiente de elección.
