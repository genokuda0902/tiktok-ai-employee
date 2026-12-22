"""Review-only technical gate; never grants publication approval."""
import json
import subprocess
import sys

def inspect(path):
    probe = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path]))
    streams = probe["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"), {})
    audio = any(s["codec_type"] == "audio" for s in streams)
    duration = float(probe["format"]["duration"])
    decode = subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", path, "-f", "null", "-"]).returncode == 0
    return {"vertical": (video.get("width"), video.get("height")) == (1080, 1920),
            "duration_ok": 20 <= duration <= 45, "audio_present": audio,
            "decode_ok": decode, "japanese_verified": False,
            "caption_sync_verified": False, "publication_approved": False}

if __name__ == "__main__":
    result = inspect(sys.argv[1])
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if all(result.values()) else 1)
