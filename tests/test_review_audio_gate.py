import unittest
from src.review_audio_gate import inspect

class ReviewGateTest(unittest.TestCase):
    def test_silent_fails(self):
        result = inspect({"streams":[{"codec_type":"video","width":1080,"height":1920}]})
        self.assertIn("missing_audio", result["issues"])
        self.assertFalse(result["technical_pass"])
    def test_audio_never_approves_publication(self):
        result = inspect({"streams":[{"codec_type":"video","width":1080,"height":1920},{"codec_type":"audio"}]})
        self.assertTrue(result["technical_pass"])
        self.assertEqual(result["publication_status"], "PUBLICATION_NOT_APPROVED")
        self.assertFalse(result["japanese_speech_verified"])

if __name__ == "__main__":
    unittest.main()
