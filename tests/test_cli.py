import subprocess
import sys
import unittest

from scio import __version__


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
            "scio core", __version__, "fase 0", "offline",
            "modelo no ha sido implementada", "raspberry pi no requerida",
        ):
            with self.subTest(term=term):
                self.assertIn(term, output)

    def test_help(self):
        output = self.run_cli("--help").stdout
        self.assertIn("status", output)
        self.assertIn("--version", output)

    def test_invalid_argument(self):
        self.assertIn("unknown", self.run_cli("unknown", 2).stderr)
