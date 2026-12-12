#!/usr/bin/env python3
"""Find competitor outlier Shorts (topic source for every ranking video).

usage: python tools/outliers.py @mrpurifiedwater @sunsolotl @tinyranks @zappyranker [--last 30] [--min 3]

For each channel: pulls the last N Shorts with view counts (yt-dlp, no download),
computes the channel median, and prints every Short at >= MIN x the median.
Needs yt-dlp and node on PATH (YouTube needs --js-runtimes node).
"""
import argparse, statistics, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("channels", nargs="+")
ap.add_argument("--last", type=int, default=30)
ap.add_argument("--min", type=float, default=3.0)
a = ap.parse_args()

for ch in a.channels:
    url = f"https://www.youtube.com/{ch}/shorts"
    # flat playlists have no view_count, so read each entry (slower but correct)
    out = subprocess.run(["yt-dlp", "--js-runtimes", "node", "--skip-download", "--playlist-end", str(a.last),
                          "--print", "%(view_count)s|%(upload_date)s|%(id)s|%(title)s", url],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    rows = []
    for line in out.splitlines():
        v, d, i, t = (line.split("|", 3) + ["", "", "", ""])[:4]
        if v.isdigit():
            rows.append((int(v), d, i, t))
    if not rows:
        print(f"{ch}: nothing found"); continue
    med = statistics.median(r[0] for r in rows)
    print(f"\n{ch}: {len(rows)} Shorts, median {med/1e6:.2f}M")
    for v, d, i, t in sorted(rows, reverse=True):
        x = v / med if med else 0
        if x >= a.min:
            print(f"  {x:5.1f}x  {v/1e6:6.1f}M  {d}  https://youtube.com/shorts/{i}  {t[:70]}")
