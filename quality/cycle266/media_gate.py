"""Fail-closed technical review gate; never grants publication approval."""
import json, subprocess, sys, unittest
def issues(data):
    streams=data.get("streams",[])
    v=next((s for s in streams if s.get("codec_type")=="video"),{})
    a=next((s for s in streams if s.get("codec_type")=="audio"),{})
    out=[]
    if (v.get("width"),v.get("height"),v.get("codec_name"))!=(1080,1920,"h264"): out.append("video_format")
    if a.get("codec_name")!="aac": out.append("missing_aac_audio")
    try:
        if not 15<=float(data["format"]["duration"])<=25: out.append("duration")
    except (KeyError,ValueError,TypeError): out.append("duration")
    return out
def inspect(path):
    data=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",path]))
    errors=issues(data)
    if subprocess.run(["ffmpeg","-v","error","-xerror","-i",path,"-f","null","-"]).returncode: errors.append("decode")
    return {"issues":errors,"technical_pass":not errors,"publication":"PUBLICATION_NOT_APPROVED","speech_and_caption_alignment":"UNVERIFIED"}
class Tests(unittest.TestCase):
    def test_silent(self):
        self.assertIn("missing_aac_audio",issues({"streams":[{"codec_type":"video","width":1080,"height":1920,"codec_name":"h264"}],"format":{"duration":20}}))
    def test_valid(self):
        self.assertEqual([],issues({"streams":[{"codec_type":"video","width":1080,"height":1920,"codec_name":"h264"},{"codec_type":"audio","codec_name":"aac"}],"format":{"duration":20}}))
    def test_empty(self):
        self.assertEqual(len(issues({})),3)
if __name__=="__main__":
    if sys.argv[1:]==["--test"]: unittest.main(argv=[sys.argv[0]])
    else:
        result=inspect(sys.argv[1]); print(json.dumps(result)); sys.exit(not result["technical_pass"])
