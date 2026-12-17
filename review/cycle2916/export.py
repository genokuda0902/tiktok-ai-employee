import subprocess,sys,json
from pathlib import Path

def export(src,dst):
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(src),'-map','0:v:0','-map','0:a:0','-c','copy','-movflags','+faststart',str(dst)],check=True)
    p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(dst)]))
    assert [s['codec_type'] for s in p['streams']]==['video','audio']
    assert (p['streams'][0]['width'],p['streams'][0]['height'])==(1080,1920)
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(dst),'-f','null','-'],check=True)
    return p
if __name__=='__main__':
    print(json.dumps(export(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
