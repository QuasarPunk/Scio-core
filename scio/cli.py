import argparse

from . import __version__


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m scio", description="Scio Core en modo offline.",
        allow_abbrev=False,
    )
    parser.add_argument("--version", action="version", version=f"Scio Core {__version__}")
    commands = parser.add_subparsers(required=True)
    commands.add_parser("status", help="Mostrar el estado sin consultar servicios.")
    parser.parse_args(argv)

    print(f"Scio Core {__version__}")
    print("Fase 0 de arranque | Modo offline")
    print("La conexión a un modelo no ha sido implementada.")
    print("Raspberry Pi no requerida.")
    return 0
