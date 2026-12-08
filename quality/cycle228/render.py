"""Review-only hook overlay. Never use on unapproved assets."""
import subprocess as sp, sys, json
from pathlib import Path
def render(src, out):
    font='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
    vf=f"drawbox=x=60:y=165:w=820:h=140:color=0x101827:t=fill:enable='lt(t,1.5)',drawtext=fontfile={font}:text='名前と金額を一瞬で分離':fontsize=54:fontcolor=white:x=76:y=205:enable='lt(t,1.5)'"
    sp.run(['ffmpeg','-y','-v','error','-i',str(src),'-vf',vf,'-c:v','libx264','-threads','4','-preset','fast','-crf','19','-an','-movflags','+faststart',str(out)],check=True)
    sp.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)
    p=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(out)]))
    v=next(s for s in p['streams'] if s['codec_type']=='video')
    assert (v['width'],v['height'])==(1080,1920)
    p.update(publication='PUBLICATION_NOT_APPROVED',posting_allowed=False,audio_present=False,hook_seconds=1.5)
    out.with_suffix('.json').write_text(json.dumps(p,indent=2))
if __name__=='__main__': render(*map(Path,sys.argv[1:3]))
