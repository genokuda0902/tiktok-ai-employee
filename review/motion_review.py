import subprocess as sp, sys

def render(source, target):
    # Review-only motion experiment; no invented speech.
    vf="scale=1200:2134,zoompan=z='1+0.0006*mod(on,96)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=24,setsar=1"
    sp.run(['ffmpeg','-v','error','-y','-i',source,'-vf',vf,'-an','-c:v','libx264','-threads','4','-preset','ultrafast','-pix_fmt','yuv420p','-movflags','+faststart',target],check=True)
    sp.run(['ffmpeg','-v','error','-xerror','-i',target,'-f','null','-'],check=True)
if __name__=='__main__': render(*sys.argv[1:])
