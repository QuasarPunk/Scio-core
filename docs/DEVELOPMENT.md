# Desarrollo en Windows 11

Abrir PowerShell en la raíz del clon. Confirmar Python 3.11 o superior y revisar la rama y los cambios existentes.

```powershell
git rev-parse --show-toplevel
git branch --show-current
git status --short
python --version
python -m scio --version
python -m scio --help
python -X utf8 -m scio status
python -m unittest discover -s tests -v
git diff --check
git status --short -uall
```

Si se usa el lanzador, verificar `py -3 --version` y sustituir `python` por `py -3`. La opción UTF-8 ayuda al capturar salida con acentos.

## Chat

Las pruebas sustituyen el transporte y no necesitan Ollama. Para el ensayo real seguir [FIRST-DIALOGUE](FIRST-DIALOGUE.md). Los valores activos están en `scio/adapters/ollama.py`. El adaptador acepta `chat(messages, timeout=120)` con segundos de espera de socket. No se lee ningún TOML local. El modo de una petición devuelve 1 ante error de chat. Ctrl+C termina con 130 y EOF con 0.

## Entorno opcional

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m scio status
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

El intérprete del entorno funciona sin activación ni cambios de política. Setuptools solo se declara para empaquetado. La ejecución desde la raíz usa la biblioteca estándar.

Guardar texto en UTF-8 con finales LF. Mantener cambios pequeños, probar sin red y actualizar progreso con evidencia. Revisar archivos nuevos por separado porque Git diff omite los que aún no tienen seguimiento.
