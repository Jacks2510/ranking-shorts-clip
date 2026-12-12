#!/usr/bin/env python3
"""Check picked clips for baked-in music (rule: no music in clips).

usage: python tools/music_check.py clip1.mp4 clip2.mp4 ...

Splits each clip with Demucs (htdemucs) and prints the mean volume of each stem.
Music shows up as loud bass AND drums (roughly above -30 dB). Animal/people sounds land in
"vocals"/"other" with bass and drums far below (-50 dB or lower).
If a clip has music: render it with only the vocals stem (set the clip's "audio" in the spec
to the stem wav) or drop the clip.
"""
import re, subprocess, sys, tempfile
from pathlib import Path

tmp = Path(tempfile.mkdtemp(prefix="demucs_"))
wavs = []
for c in sys.argv[1:]:
    w = tmp / f"{Path(c).stem}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", c, "-vn", "-ac", "2", "-ar", "44100", str(w)], check=True)
    wavs.append(w)
subprocess.run([sys.executable, "-m", "demucs", "-n", "htdemucs", "-o", str(tmp / "out"), *map(str, wavs)],
               check=True, capture_output=True)
for w in wavs:
    vals = []
    for s in ("vocals", "bass", "drums", "other"):
        err = subprocess.run(["ffmpeg", "-i", str(tmp / "out/htdemucs" / w.stem / f"{s}.wav"), "-af", "volumedetect",
                              "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
        m = re.search(r"mean_volume: (-?[\d.]+)", err)
        vals.append(f"{s}={m.group(1) if m else '?'}")
    print(w.stem, " ".join(vals))
print("stems kept in", tmp / "out/htdemucs")
