import subprocess,sys,unittest
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def graph():
    gate="lt(t,1.5)"
    return f"drawbox=x=55:y=420:w=970:h=160:color=0x092432:t=fill:enable='{gate}',drawtext=fontfile={FONT}:text='質問でチームを変える':fontsize=64:fontcolor=white:x=(w-tw)/2:y=455:enable='{gate}'"
def render(src,dst):
    subprocess.run(['ffmpeg','-y','-i',src,'-vf',graph(),'-c:v','libx264','-threads','4','-preset','ultrafast','-crf','19','-c:a','copy','-movflags','+faststart',dst],check=True)
class Regression(unittest.TestCase):
    def test_both_layers_gated(self):
        self.assertEqual(graph().count("enable='lt(t,1.5)'"),2)
if __name__=='__main__':
    if sys.argv[1:]==['--test']: unittest.main(argv=[sys.argv[0]])
    else: render(*sys.argv[1:])
