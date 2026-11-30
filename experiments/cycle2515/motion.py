from pathlib import Path
import subprocess as sp

def frames(bounds, fps=30):
    edges=[round(x*fps) for x in bounds]
    return [b-a for a,b in zip(edges,edges[1:])]

def animate(root, bounds):
    root=Path(root); clips=[]
    for i,n in enumerate(frames(bounds)):
        out=root/f'motion{i}.mp4'; clips.append(out)
        vf=f"scale=2160:3840,zoompan=z='1+0.025*on/{max(n-1,1)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30"
        sp.run(['ffmpeg','-v','error','-y','-i',str(root/f'scene{i}.png'),'-vf',vf,'-frames:v',str(n),'-c:v','libx264','-threads','4','-preset','ultrafast','-crf','20','-pix_fmt','yuv420p',str(out)],check=True)
    manifest=root/'motion.txt'; manifest.write_text(''.join(f"file '{p.name}'\n" for p in clips))
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(manifest),'-i',str(root/'narration.m4a'),'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',str(root/'review.mp4')],check=True)
