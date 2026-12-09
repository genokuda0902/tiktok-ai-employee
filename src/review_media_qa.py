import json, subprocess, sys

def inspect(path):
    p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',path]))
    v=next((s for s in p['streams'] if s['codec_type']=='video'),{})
    a=next((s for s in p['streams'] if s['codec_type']=='audio'),{})
    issues=[]
    if (v.get('width'),v.get('height'))!=(1080,1920): issues.append('resolution')
    if not a: issues.append('missing_audio')
    d=subprocess.run(['ffmpeg','-v','error','-xerror','-i',path,'-f','null','-'],capture_output=True)
    if d.returncode: issues.append('decode_failure')
    return dict(issues=issues,decode_ok=d.returncode==0,video=v.get('codec_name'),audio=a.get('codec_name'),duration=float(p['format']['duration']),resolution=[v.get('width'),v.get('height')],publication_approved=False)
if __name__=='__main__': print(json.dumps(inspect(sys.argv[1]),indent=2))
