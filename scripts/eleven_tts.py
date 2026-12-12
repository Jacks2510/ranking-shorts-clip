#!/usr/bin/env python3
"""Free-tier ElevenLabs TTS with a disk cache (same text + voice = no new credits).

usage (module): from eleven_tts import tts; path = tts("That car has trust issues now")
usage (cli):    python scripts/eleven_tts.py "line" [voice_id]
Key: ELEVENLABS_API_KEY env var (never printed or logged). Output: assets/voice_cache/<hash>.mp3
"""
import hashlib, json, os, ssl, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "assets/voice_cache"
DEFAULT_VOICE = "pNInz6obpgDQGcFmaJgB"  # "Adam", a premade voice available on the free tier
MODEL = "eleven_flash_v2_5"            # lowest credit cost per character


def _ctx():
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def tts(text, voice=DEFAULT_VOICE):
    CACHE.mkdir(parents=True, exist_ok=True)
    out = CACHE / (hashlib.sha1(f"{voice}|{MODEL}|{text}".encode()).hexdigest()[:16] + ".mp3")
    if out.exists():
        return out
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        sys.exit("ELEVENLABS_API_KEY is not set")
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128",
        data=json.dumps({"text": text, "model_id": MODEL,
                         "voice_settings": {"stability": 0.4, "similarity_boost": 0.75, "style": 0.3}}).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
    try:
        with urllib.request.urlopen(req, context=_ctx(), timeout=60) as r:
            out.write_bytes(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs error {e.code}: {e.read()[:300].decode(errors='replace')}")  # free-tier quota errors show here
    return out


if __name__ == "__main__":
    print(tts(sys.argv[1], *(sys.argv[2:3] or [])))
