import importlib.machinery
import importlib.util
from pathlib import Path
import unittest


path = Path(__file__).parents[1] / "Code"
loader = importlib.machinery.SourceFileLoader("simple_chatbot", str(path))
spec = importlib.util.spec_from_loader(loader.name, loader)
chatbot = importlib.util.module_from_spec(spec)
loader.exec_module(chatbot)


class ChatbotTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(
            chatbot.respond("hello")[0],
            ["Bot: Hi! How may I help you?"],
        )

    def test_multiple_rules_can_match(self):
        replies, should_exit = chatbot.respond("hello, what is your name and who are you?")
        self.assertEqual(len(replies), 3)
        self.assertFalse(should_exit)

    def test_goodbye_takes_priority(self):
        self.assertEqual(chatbot.respond("hello, bye"), (["Bot: Goodbye"], True))

    def test_unmatched_input_is_echoed(self):
        self.assertEqual(chatbot.respond("tell me a story"), (["Bot: tell me a story"], False))


if __name__ == "__main__":
    unittest.main()
