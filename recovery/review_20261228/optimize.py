import subprocess,sys,json
from pathlib import Path

def run(source,output):
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(source),'-map','0:v:0','-map','0:a?','-c:v','libx264','-preset','fast','-crf','20','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(output)],check=True)
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(output),'-f','null','-'],check=True)
    def probe(p): return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
    a,b=probe(source),probe(output)
    v=lambda x:next(s for s in x['streams'] if s['codec_type']=='video')
    assert (v(a)['width'],v(a)['height'],v(a)['nb_frames'])==(v(b)['width'],v(b)['height'],v(b)['nb_frames'])
    assert any(s['codec_type']=='audio' for s in a['streams'])==any(s['codec_type']=='audio' for s in b['streams'])
    return {'before_bytes':Path(source).stat().st_size,'after_bytes':Path(output).stat().st_size,'width':v(b)['width'],'height':v(b)['height'],'frames':v(b)['nb_frames'],'duration':b['format']['duration'],'audio_present':any(s['codec_type']=='audio' for s in b['streams']),'decode':'pass','publication_approved':False}
if __name__=='__main__': print(json.dumps(run(*sys.argv[1:]),indent=2))
