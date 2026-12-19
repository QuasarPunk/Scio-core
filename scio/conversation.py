from collections import deque

from .adapters.ollama import ChatError, chat

IDENTITY = (
    "Sos Scio, un asistente en desarrollo. Respondé en español natural, "
    "de forma breve, directa y colaborativa. Reconocé lo que desconocés. "
    "Solo conversás por texto, sin herramientas ni acceso a archivos o Internet."
)
MAX_MESSAGE = 1200
MAX_INPUT_BYTES = 3500


class Conversation:
    def __init__(self, respond=chat):
        self.respond = respond
        self.history = deque(maxlen=4)

    def reset(self):
        self.history.clear()

    def ask(self, text):
        text = text.strip()
        if not text:
            return ""
        if len(text) > MAX_MESSAGE:
            raise ChatError(f"Acortá el mensaje a {MAX_MESSAGE} caracteres como máximo.")
        system = {"role": "system", "content": IDENTITY}
        user = {"role": "user", "content": text}
        remaining = MAX_INPUT_BYTES - len((IDENTITY + text).encode())
        if remaining < 0:
            raise ChatError("La entrada supera el presupuesto UTF-8. Acortá el mensaje.")
        previous = []
        for pair in reversed(self.history):
            remaining -= sum(len(item["content"].encode()) for item in pair)
            if remaining < 0:
                break
            previous[0:0] = pair
        answer = self.respond([system, *previous, user])
        self.history.append((user, {"role": "assistant", "content": answer}))
        return answer
