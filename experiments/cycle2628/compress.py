"""Review-only MP4 compression; no publishing."""
import subprocess
import sys

def command(src, dst):
    return ["ffmpeg","-v","error","-y","-i",src,"-c:v","libx264","-preset","fast","-crf","23","-threads","4","-c:a","copy","-movflags","+faststart",dst]

def compress(src, dst):
    if src == dst:
        raise ValueError("Use a distinct output")
    subprocess.run(command(src,dst),check=True)

if __name__ == "__main__":
    compress(*sys.argv[1:])
