import subprocess
import sys
import unittest
from unittest.mock import patch
from io import StringIO

from scio import __version__
from scio.cli import main
from scio.adapters.ollama import ChatError


class TestCLI(unittest.TestCase):
    def run_cli(self, argument, expected=0):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", "-m", "scio", argument],
            capture_output=True,
            encoding="utf-8",
            timeout=10,
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        return result

    def test_version(self):
        self.assertIn(__version__, self.run_cli("--version").stdout)

    def test_status(self):
        output = self.run_cli("status").stdout.casefold()
        for term in (
            "scio core", __version__, "fase 1a", "offline",
            "ollama", "sin verificar", "raspberry pi no requerida",
        ):
            with self.subTest(term=term):
                self.assertIn(term, output)

    def test_help(self):
        output = self.run_cli("--help").stdout
        self.assertIn("status", output)
        self.assertIn("chat", output)
        self.assertIn("--version", output)

    def test_invalid_argument(self):
        self.assertIn("unknown", self.run_cli("unknown", 2).stderr)

    @patch("scio.cli.Conversation")
    def test_once(self, factory):
        session = factory.return_value
        session.ask.return_value = "Respuesta de prueba"
        with patch("sys.stdout", new_callable=StringIO) as out:
            self.assertEqual(main(["chat", "--once", "hola"]), 0)
            self.assertEqual(out.getvalue().strip(), "Respuesta de prueba")
        session.ask.assert_called_once_with("hola")
        session.ask.side_effect = ChatError("Sin conexión")
        with patch("sys.stderr", new_callable=StringIO) as err:
            self.assertEqual(main(["chat", "--once", "hola"]), 1)
            self.assertIn("Sin conexión", err.getvalue())
            self.assertNotIn("Traceback", err.getvalue())

    @patch("scio.cli.Conversation")
    def test_commands(self, factory):
        with patch("builtins.input", side_effect=[" ", ":reset", ":salir"]), patch("sys.stdout"):
            self.assertEqual(main(["chat"]), 0)
        factory.return_value.reset.assert_called_once()
        factory.return_value.ask.assert_not_called()

    def test_exit(self):
        for exc, code in [(EOFError, 0), (KeyboardInterrupt, 130)]:
            with patch("builtins.input", side_effect=exc):
                self.assertEqual(main(["chat"]), code)
