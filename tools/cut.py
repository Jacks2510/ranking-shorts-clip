#!/usr/bin/env python3
"""Cut review candidates from a plain-text list, to send for picks before building.

usage: python tools/cut.py LIST.txt SRC_DIR OUT_DIR

LIST.txt, one clip per line:   id  source_file_without_ext  start_s  end_s  short_name
  e.g.   a1  dracorayes_7221385621707754798  0  6.1  camel_in_truck_mehhh
Writes OUT_DIR/<id>_<short_name>.mp4 (re-encoded so every player can open it).
"""
import subprocess, sys
from pathlib import Path

lst, src, out = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
for line in open(lst, encoding="utf-8"):
    p = line.split()
    if len(p) < 5 or line.startswith("#"):
        continue
    cid, f, a, b, name = p[:5]
    o = out / f"{cid}_{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", a, "-to", b, "-i", str(src / f"{f}.mp4"),
                    "-c:v", "libx264", "-crf", "20", "-preset", "fast", "-c:a", "aac", str(o)], check=True)
    print("wrote", o)
