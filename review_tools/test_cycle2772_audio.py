import unittest
from cycle2772_audio import command

class AudioTest(unittest.TestCase):
    def test_video_preserved(self):
        self.assertEqual(command("in.mp4", "out.mp4")[command("in.mp4", "out.mp4").index("-c:v")+1], "copy")
    def test_target(self):
        self.assertIn("loudnorm=I=-16:TP=-2.5:LRA=7", command("in.mp4", "out.mp4"))

if __name__ == "__main__":
    unittest.main()
