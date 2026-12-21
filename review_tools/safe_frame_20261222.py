"""Review-only transform; use only approved review inputs. No publication."""
import subprocess
import sys
def render(source, target):
    subprocess.run(["ffmpeg","-v","error","-y","-i",source,"-vf","scale=864:1536,pad=1080:1920:72:96:color=0x101827,setsar=1","-c:v","libx264","-threads","4","-preset","ultrafast","-crf","19","-pix_fmt","yuv420p","-movflags","+faststart","-c:a","copy",target],check=True)
    subprocess.run(["ffmpeg","-v","error","-xerror","-i",target,"-f","null","-"],check=True)
if __name__ == "__main__":
    render(*sys.argv[1:])
