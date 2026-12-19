import unittest
from unittest.mock import Mock

from scio.conversation import ChatError, Conversation


class TestConversation(unittest.TestCase):
    def setUp(self):
        self.reply = Mock(return_value="respuesta")
        self.session = Conversation(self.reply)

    def messages(self):
        return self.reply.call_args.args[0]

    def test_pairs(self):
        self.session.ask("uno")
        self.session.ask("dos")
        self.assertEqual([m["role"] for m in self.messages()],
                         ["system", "user", "assistant", "user"])
        for i in range(5):
            self.session.ask(str(i))
        self.assertEqual([m["content"] for m in self.messages()[1::2]], list("01234"))
        self.session.reset()
        self.session.ask("inicio")
        self.assertEqual(len(self.messages()), 2)

    def test_budget(self):
        self.session.ask(" ")
        for text in ["a" * 1201, "🙂" * 1100]:
            with self.assertRaises(ChatError):
                self.session.ask(text)
        self.reply.assert_not_called()
        self.session.ask("a" * 1200)
        self.session.ask("b" * 1200)
        self.session.ask("c" * 1200)
        self.assertEqual(len(self.messages()), 4)

    def test_failed_turn(self):
        self.reply.side_effect = ChatError("fallo")
        with self.assertRaises(ChatError):
            self.session.ask("fallido")
        self.assertFalse(self.session.history)
