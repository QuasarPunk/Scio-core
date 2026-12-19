import json
import unittest
from unittest.mock import Mock, patch

from scio.adapters.ollama import ChatError, chat


class TestOllama(unittest.TestCase):
    @patch("scio.adapters.ollama.HTTPConnection")
    def test_request(self, connection):
        response = connection.return_value.getresponse.return_value
        response.status = 200
        response.read.return_value = '{"message":{"thinking":"oculto","content":"¡Sí!"}}'.encode()
        messages = [{"role": "user", "content": "¿Cómo?"}]
        self.assertEqual(chat(messages), "¡Sí!")
        connection.assert_called_once_with("127.0.0.1", 11434, timeout=120)
        method, path, body, headers = connection.return_value.request.call_args.args
        self.assertEqual((method, path), ("POST", "/api/chat"))
        self.assertEqual(headers["Content-Type"], "application/json")
        self.assertEqual(json.loads(body.decode()), {
            "messages": messages, "model": "qwen3.5:4b",
            "stream": False, "think": False,
            "options": {"num_ctx": 4096, "num_predict": 256},
        })

    @patch("scio.adapters.ollama.HTTPConnection")
    def test_http_and_redirect(self, connection):
        response = connection.return_value.getresponse.return_value
        response.headers = {"Location": "https://example.invalid"}
        for status, msg in [(307, "307"), (404, "Modelo"), (500, "500")]:
            connection.reset_mock()
            response.status = status
            with self.assertRaisesRegex(ChatError, msg):
                chat([])
            connection.assert_called_once()
            connection.return_value.request.assert_called_once()
            connection.return_value.close.assert_called_once()

    @patch("scio.adapters.ollama.HTTPConnection")
    def test_no_overrides(self, connection):
        for key, value in [("url", "https://example.invalid"), ("model", "other:cloud")]:
            with self.assertRaises(TypeError):
                chat([], **{key: value})
        connection.assert_not_called()

    def test_connection_errors(self):
        for exc, msg in [(TimeoutError, "3 s"), (ConnectionRefusedError, "Abrí Ollama")]:
            transport = Mock(side_effect=exc)
            with self.assertRaisesRegex(ChatError, msg):
                chat([], timeout=3, transport=transport)
            transport.assert_called_once()

    def test_bad_response(self):
        for data in [b'', b'bad', b'[]', b'{"message":{"thinking":"private"}}']:
            with self.assertRaises(ChatError):
                chat([], transport=Mock(return_value=data))
