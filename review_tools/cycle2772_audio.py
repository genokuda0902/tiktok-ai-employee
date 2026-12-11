"""Review-only audio normalization; no publishing."""
import subprocess
import sys

def command(source, output):
    return ["ffmpeg", "-v", "error", "-i", source, "-map", "0:v", "-map", "0:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-2.5:LRA=7", "-ar", "48000", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-y", output]

def render(source, output):
    subprocess.run(command(source, output), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", output, "-f", "null", "-"], check=True)

if __name__ == "__main__":
    render(*sys.argv[1:])
