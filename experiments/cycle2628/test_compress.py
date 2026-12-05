import unittest
from compress import command, compress

class CompressionTest(unittest.TestCase):
    def test_settings(self):
        cmd = command("in.mp4", "out.mp4")
        self.assertEqual(cmd[cmd.index("-c:a")+1], "copy")
        self.assertEqual(cmd[cmd.index("-crf")+1], "23")
        self.assertIn("+faststart", cmd)
    def test_no_overwrite_source(self):
        with self.assertRaises(ValueError):
            compress("same.mp4", "same.mp4")

if __name__ == "__main__":
    unittest.main()
