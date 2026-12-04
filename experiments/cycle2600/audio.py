import subprocess,sys,json,re

def measure(path):
 p=subprocess.run(['ffmpeg','-hide_banner','-i',path,'-af','loudnorm=I=-16:TP=-2:LRA=7:print_format=json','-vn','-f','null','-'],capture_output=True,text=True,check=True)
 return json.loads(re.findall(r'\{[^{}]+\}',p.stderr)[-1])
def acceptable(m):
 return abs(float(m['input_i'])+16)<=1 and float(m['input_tp'])<=-1.5
if __name__=='__main__':
 src,dst=sys.argv[1:]; before=measure(src)
 subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-map','0:v','-map','0:a','-c:v','copy','-af','loudnorm=I=-16:TP=-2:LRA=7','-ar','48000','-c:a','aac','-b:a','160k','-movflags','+faststart',dst],check=True)
 after=measure(dst); print(json.dumps({'before':before,'after':after,'pass':acceptable(after)},indent=2)); assert acceptable(after)
