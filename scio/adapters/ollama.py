import json
from http.client import HTTPConnection, HTTPException

MODEL = "qwen3.5:4b"
CONTEXT = 4096
TIMEOUT = 120
PREDICT = 256


class ChatError(Exception):
    """Fallo de conversación que se puede mostrar sin exponer contenido."""


def post(body, timeout):
    # Conexión directa. HTTPConnection no sigue redirecciones ni usa proxies.
    connection = HTTPConnection("127.0.0.1", 11434, timeout=timeout)
    try:
        connection.request("POST", "/api/chat", body, {"Content-Type": "application/json"})
        response = connection.getresponse()
        if response.status == 404:
            raise ChatError(f"Modelo no disponible. Verificá {MODEL} con ollama list.")
        if response.status != 200:
            raise ChatError(f"Ollama respondió HTTP {response.status}. Revisá el servicio local.")
        return response.read()
    finally:
        connection.close()


def chat(messages, *, timeout=TIMEOUT, transport=post):
    body = json.dumps({
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "think": False,
        "options": {"num_ctx": CONTEXT, "num_predict": PREDICT},
    }, ensure_ascii=False).encode("utf-8")
    try:
        raw = transport(body, timeout)
    except TimeoutError as exc:
        raise ChatError(f"Ollama superó {timeout} s. Volvé a intentar.") from exc
    except (OSError, HTTPException) as exc:
        raise ChatError("Sin conexión local. Abrí Ollama y volvé a intentar.") from exc

    if not raw.strip():
        raise ChatError("Respuesta vacía de Ollama.")
    try:
        result = json.loads(raw.decode("utf-8"))
    except ValueError as exc:
        raise ChatError("JSON inválido de Ollama.") from exc
    message = result.get("message") if isinstance(result, dict) else None
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, str) or not content.strip():
        raise ChatError("Ollama no devolvió contenido final.")
    return content.strip()
