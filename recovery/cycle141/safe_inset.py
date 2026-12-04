"""Review-only transform; never publishes. Input must be approved for review."""
import subprocess, sys
def geometry():
    return (1000,1778,20,30)
def render(source, target):
    w,h,x,y=geometry()
    subprocess.run(["ffmpeg","-v","error","-y","-i",source,"-vf",f"scale={w}:{h},pad=1080:1920:{x}:{y}:color=0x101b2d","-c:v","libx264","-threads","3","-preset","ultrafast","-crf","19","-movflags","+faststart",target],check=True)
    subprocess.run(["ffmpeg","-v","error","-i",target,"-f","null","-"],check=True)
def test_geometry():
    w,h,x,y=geometry()
    assert w%2==h%2==0
    assert 1080-w-x==60 and 1920-h-y==112
if __name__=="__main__":
    test_geometry()
    if len(sys.argv)==3: render(*sys.argv[1:])
