"""Review-only audio finishing; never publishes."""
import subprocess
import sys
import unittest

def command(source, target):
    if source == target:
        raise ValueError("Separate review output required")
    return ["ffmpeg","-y","-i",source,"-c:v","copy","-af","alimiter=limit=0.79:level=false","-c:a","aac","-b:a","192k","-movflags","+faststart",target]

class Tests(unittest.TestCase):
    def test_guard(self):
        self.assertIn("alimiter=limit=0.79:level=false", command("a.mp4","b.mp4"))
    def test_no_overwrite(self):
        with self.assertRaises(ValueError):
            command("a.mp4","a.mp4")

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        unittest.main(argv=[sys.argv[0]])
    else:
        subprocess.run(command(*sys.argv[1:]),check=True)
