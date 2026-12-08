import subprocess, sys, json
from pathlib import Path

def render(src, out):
    vf='scale=864:1536,pad=1080:1920:48:32:color=0x101827,setsar=1'
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(src),'-vf',vf,'-c:v','libx264','-threads','4','-preset','fast','-crf','19','-c:a','copy','-movflags','+faststart',str(out)],check=True)
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)
    p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(out)]))
    v=next(s for s in p['streams'] if s['codec_type']=='video')
    assert (v['width'],v['height'])==(1080,1920)
    p['publication']='PUBLICATION_NOT_APPROVED'
    p['audio_present']=any(s['codec_type']=='audio' for s in p['streams'])
    out.with_suffix('.json').write_text(json.dumps(p,indent=2))
if __name__=='__main__': render(*map(Path,sys.argv[1:3]))
