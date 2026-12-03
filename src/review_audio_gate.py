"""Review-only technical gate; never grants publication approval."""
import json
import subprocess
import sys

def inspect(probe):
    streams = probe.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), {})
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    issues = []
    if (video.get("width"), video.get("height")) != (1080, 1920):
        issues.append("invalid_resolution")
    if not audio:
        issues.append("missing_audio")
    return {"issues": issues, "technical_pass": not issues,
            "publication_status": "PUBLICATION_NOT_APPROVED",
            "japanese_speech_verified": False, "caption_sync_verified": False}

def probe_file(path):
    data = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", path])
    return inspect(json.loads(data))

if __name__ == "__main__":
    result = probe_file(sys.argv[1])
    print(json.dumps(result))
    sys.exit(0 if result["technical_pass"] else 1)
