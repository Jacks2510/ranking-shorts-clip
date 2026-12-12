#!/usr/bin/env python3
"""Contact sheet + loudness peaks for every clip in a folder, so you can find each clip's moment fast.

usage: python tools/sheet.py DIR [--frames 16]

Writes DIR/sheet.jpg (one row per clip, in the printed order, FRAMES evenly spaced frames each)
and prints each clip's 4 loudest half-seconds as  time(dB).
The loudest moment is usually the payoff, but always check the frame: the animal or person has to
visibly do the thing at that time (a loud bit where nothing happens on screen is useless).
"""
import argparse, re, subprocess
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("dir")
ap.add_argument("--frames", type=int, default=16)
a = ap.parse_args()
d = Path(a.dir)
files = sorted(p for p in d.iterdir() if p.suffix.lower() in (".mp4", ".mov", ".webm", ".mkv"))
rows = []
for i, f in enumerate(files, 1):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                               capture_output=True, text=True).stdout.strip() or 1)
    row = d / f"_row{i}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-vf",
                    f"fps={a.frames}/{dur},scale=74:130:force_original_aspect_ratio=decrease,pad=74:130:(ow-iw)/2:(oh-ih)/2,tile={a.frames}x1",
                    "-frames:v", "1", str(row)], check=True)
    rows.append(row)
    err = subprocess.run(["ffmpeg", "-i", str(f), "-af",
                          "asetnsamples=22050,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level",
                          "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
    lv = [(k * 0.5, float(v)) for k, v in enumerate(re.findall(r"RMS_level=(-?[\d.]+|-inf)", err)) if v != "-inf"]
    top = " ".join(f"{t:g}({db:.0f})" for t, db in sorted(lv, key=lambda x: -x[1])[:4])
    print(f"{i:2} {f.name[:40]:40} {dur:5.1f}s  {top}")
if rows:
    args = sum((["-i", str(r)] for r in rows), [])
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", f"vstack={len(rows)}" if len(rows) > 1 else "null",
                    str(d / "sheet.jpg")], check=True)
    for r in rows:
        r.unlink()
    print("wrote", d / "sheet.jpg")
