import unittest
from voiceguard.triage import triage_utterance


class TestVoiceGuard(unittest.TestCase):
    def test_triage(self):
        self.assertEqual(triage_utterance("I see unauthorized charge")["priority"], "P1")
        self.assertEqual(triage_utterance("Check my balance")["twiml_action"], "respond_ai")


if __name__ == "__main__":
    unittest.main()
