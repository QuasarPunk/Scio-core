import argparse
import sys

from . import __version__
from .adapters.ollama import ChatError
from .conversation import Conversation


def run_chat(once):
    session = Conversation()
    try:
        while True:
            text = (input("Vos> ") if once is None else once).strip()
            if text == ":salir":
                return 0
            if text == ":reset":
                session.reset()
                print("Historial borrado.")
            elif text:
                try:
                    print(session.ask(text))
                except ChatError as exc:
                    print(f"Error de chat — {exc}", file=sys.stderr)
                    if once is not None:
                        return 1
            if once is not None:
                return 0
    except EOFError:
        return 0
    except KeyboardInterrupt:
        return 130


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m scio", description="Scio Core · diálogo local",
        allow_abbrev=False,
    )
    parser.add_argument("--version", action="version", version=f"Scio Core {__version__}")
    commands = parser.add_subparsers(required=True, dest="command")
    commands.add_parser("status", help="Mostrar el estado sin consultar servicios.")
    chat = commands.add_parser("chat", help="Conversar con Ollama local.",
                               description="Usá :reset para borrar el historial y :salir para terminar.")
    chat.add_argument("--once", metavar="TEXTO", help="Enviar un mensaje y terminar.")
    args = parser.parse_args(argv)
    if args.command == "chat":
        return run_chat(args.once)

    print(f"Scio Core {__version__}")
    print("Fase 1A | Estado offline")
    print("Chat local con Ollama implementado. Servicio y modelo sin verificar.")
    print("Sin herramientas ni memoria persistente. Raspberry Pi no requerida.")
    return 0
