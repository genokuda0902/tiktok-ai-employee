import subprocess, sys

def filter_graph(end=3.3):
    if not 0 < end <= 5: raise ValueError('invalid hook duration')
    return f"drawbox=x=0:y=1180:w=1080:h=740:color=0x0b2030:t=fill:enable='lt(t,{end})'"

def render(src, dst):
    subprocess.run(['ffmpeg','-y','-i',str(src),'-vf',filter_graph(),'-map','0:v:0','-map','0:a:0','-c:v','libx264','-preset','ultrafast','-threads','4','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(dst)],check=True)

if __name__=='__main__': render(*sys.argv[1:3])
