import subprocess,sys
def geometry():
    return 864,1536,48,80
def render(src,dst):
    w,h,x,y=geometry()
    subprocess.run(['ffmpeg','-y','-i',src,'-vf',f'scale={w}:{h},pad=1080:1920:{x}:{y}:color=0x081e2b','-c:v','libx264','-preset','fast','-crf','19','-threads','4','-c:a','copy','-movflags','+faststart',dst],check=True)
if __name__=='__main__':
    if sys.argv[1:]==['--test']:
        w,h,x,y=geometry(); assert w*1920==h*1080 and x+w<=912 and y+h<=1620
    else: render(*sys.argv[1:])
