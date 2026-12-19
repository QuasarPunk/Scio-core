# Scio Core · v0.0.1

Scio es un proyecto de QuasarPunk para reunir el contexto disperso entre archivos, proyectos, agenda y correo bajo el control del usuario. En fase 0 solo hay una CLI offline con ayuda, versión y estado estático. Todavía no conversa, lee configuración, consulta servicios ni guarda datos.

## Probar desde la raíz en PowerShell

Se necesita Python 3.11 o superior con su biblioteca estándar. El anfitrión inicial es Windows 11. No hace falta instalar el paquete ni conectar una Raspberry Pi.

```powershell
python --version
python -m scio --version
python -m scio --help
python -m scio status
python -m unittest discover -s tests -v
```

## Mapa del repositorio

- `scio/` contiene el paquete y `tests/` verifica la CLI.
- `pyproject.toml` define los metadatos. [config.example.toml](config.example.toml) ilustra una configuración futura.
- `Archivos/` conserva las fuentes fundacionales. Revisar privacidad antes de publicar o agregar al índice.
- `docs/` reúne [arquitectura](docs/ARCHITECTURE.md), [identidad](docs/IDENTITY.md), [seguridad](docs/SECURITY.md) y [desarrollo](docs/DEVELOPMENT.md).
- Consultar [progreso](docs/PROGRESS.md), [fases](docs/ROADMAP.md), [cambios](CHANGELOG.md) y [guía para agentes](AGENTS.md).

La fase 1 medirá el equipo y probará diálogo directo con Ollama local antes de evaluar Hermes Agent externo según la [decisión propuesta](docs/adr/0001-agent-runtime.md). Scio conservará sus datos y permisos.

Licencia pendiente de elección.
