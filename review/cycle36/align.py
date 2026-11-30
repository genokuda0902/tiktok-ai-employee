"""Review-only stream alignment; never grants publication approval."""
import json, subprocess, sys

def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))['streams']

def duration(streams, kind):
    return float(next(s['duration'] for s in streams if s['codec_type']==kind))

def command(source, target, seconds):
    if not 0 < seconds < 600 or source == target:
        raise ValueError('invalid duration or output')
    return ['ffmpeg','-y','-i',source,'-map','0:v:0','-map','0:a:0','-c:v','copy','-af',f'apad,atrim=duration={seconds:.6f}','-c:a','aac','-b:a','192k','-t',f'{seconds:.6f}','-movflags','+faststart',target]

def main(source,target):
    before=probe(source)
    subprocess.run(command(source,target,duration(before,'video')),check=True)
    after=probe(target)
    delta=abs(duration(after,'video')-duration(after,'audio'))
    print(json.dumps({'before':before,'after':after,'delta_seconds':delta,'publication':'NOT_APPROVED'},indent=2))
    if delta > .04: raise RuntimeError('stream duration mismatch')

if __name__=='__main__': main(*sys.argv[1:])
