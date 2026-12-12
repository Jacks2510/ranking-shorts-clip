#!/usr/bin/env python3
"""Ranking Short renderer (ClipFlicks / "Ranking ..." format).

usage: python scripts/rank_render.py specs/rank01/rank01.json

Layout: 1080x1920. A black title bar on top ("Ranking <colored words>"), then each phone clip
fit to 1080x(1920-BAR) over a blurred fill. A numbered 1..N list sits down the left edge, and
each slot's label appears when its clip starts and stays on screen.
Audio: original clip audio (always kept) + SFX at absolute output times + an optional low music bed.
Vault: Ranking shorts/Ranking Log.md
"""
import json, subprocess, sys, os, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
spec = json.load(open(sys.argv[1], encoding="utf-8"))
W, H = 1080, 1920
BAR = spec.get("bar", 300)
VH = H - BAR
FONT_BIG = str(ROOT / "brand/fonts/Montserrat-Black.ttf")
EMOJI = "C:/Windows/Fonts/seguiemj.ttf"
NUM_COLORS = ["#FFD21F", "#D9D9D9", "#E08A3C", "#FF3B3B", "#2F8CFF", "#3CD35A", "#C86BFF", "#FF8AD8"]
MEDAL = {1: "#FFC81E", 2: "#C9CED6", 3: "#CD7F32"}  # rank 4+ = blue (user rule 2026-12-11)
NUM_STYLE = spec.get("num_style", "medal")  # "medal" (white fill, colored stroke) or "fill" (old colored fill)
tmp = Path(tempfile.mkdtemp(prefix="rank_"))
src = spec["source"]
clips = spec["clips"]
N = spec.get("slots", len(clips))


def is_emoji(ch):
    o = ord(ch)
    return o >= 0x2190 and not (0x3000 <= o <= 0x9FFF)


def draw_mixed(d, img, xy, text, size, fill, stroke=8):
    """Draw text with emoji in color (Segoe UI Emoji) and other chars in the heavy font."""
    f = ImageFont.truetype(FONT_BIG, size)
    fe = ImageFont.truetype(EMOJI, int(size * 0.9))
    x, y = xy
    for ch in text:
        if ch in "\ufe0f\u200d":
            continue
        if is_emoji(ch):
            d.text((x, y + size * 0.08), ch, font=fe, embedded_color=True)
            x += d.textlength(ch, font=fe) + 4
        else:
            d.text((x, y), ch, font=f, fill=fill, stroke_width=stroke, stroke_fill="black")
            x += d.textlength(ch, font=f)
    return x


def text_w(d, text, size):
    f = ImageFont.truetype(FONT_BIG, size)
    return d.textlength(text, font=f)


def overlay_png(revealed, path):
    """Full-frame RGBA: title bar + numbers + the labels revealed so far."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BAR], fill=(0, 0, 0, 255))
    # title: list of lines, each a list of [text, color]
    ts = spec.get("title_size", 92)
    lines = spec["title"]
    y = (BAR - len(lines) * (ts + 14)) // 2
    for line in lines:
        total = sum(text_w(d, t, ts) for t, _ in line)
        x = (W - total) / 2
        for t, col in line:
            f = ImageFont.truetype(FONT_BIG, ts)
            d.text((x, y), t, font=f, fill=col, stroke_width=4, stroke_fill="black")
            x += text_w(d, t, ts)
        y += ts + 14
    # numbered list
    top, step = BAR + spec.get("list_top", 40), spec.get("list_step", 135)
    ns, ls = spec.get("num_size", 70), spec.get("label_size", 40)
    nf = ImageFont.truetype(FONT_BIG, ns)
    for i in range(N):
        yy = top + i * step
        if NUM_STYLE == "medal":
            d.text((28, yy), f"{i+1}.", font=nf, fill="white", stroke_width=7, stroke_fill=MEDAL.get(i + 1, "#2F8CFF"))
        else:
            d.text((28, yy), f"{i+1}.", font=nf, fill=NUM_COLORS[i % len(NUM_COLORS)], stroke_width=6, stroke_fill="black")
        lab = revealed.get(i + 1)
        if lab:
            draw_mixed(d, img, (28 + d.textlength(f"{i+1}.", font=nf) + 10, yy + (ns - ls) * 0.55), lab, ls, "white", 5)
    img.save(path)


def marker_png(m, path):
    """Red arrow (tip at x,y, coming from 'from' corner) or red circle around x,y. Output-frame pixels."""
    from math import atan2, cos, sin
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x, y = m["x"], m["y"]
    if m.get("type", "arrow") == "circle":
        r = m.get("r", 120)
        for wid, col in ((22, "white"), (14, "#FF1E1E")):
            d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=wid)
    else:
        L = m.get("len", 230)
        dx, dy = {"tl": (-1, -1), "tr": (1, -1), "bl": (-1, 1), "br": (1, 1), "t": (0, -1), "b": (0, 1), "l": (-1, 0), "r": (1, 0)}[m.get("from", "tl")]
        n = (dx * dx + dy * dy) ** 0.5
        sx, sy = x + dx / n * L, y + dy / n * L
        ang = atan2(y - sy, x - sx)
        hl, hw = 70, 50
        bx, by = x - hl * cos(ang), y - hl * sin(ang)
        head = [(x, y), (bx + hw * sin(ang), by - hw * cos(ang)), (bx - hw * sin(ang), by + hw * cos(ang))]
        for wid, col, grow in ((34, "white", 8), (22, "#FF1E1E", 0)):
            d.line([(sx, sy), (bx, by)], fill=col, width=wid)
            d.polygon(head, fill=col, outline=col, width=grow or 1)
    img.save(path)


def zoom_expr(k, c):
    """Per-frame scale factor. Opener: smooth zoom-in. Others: quick 'pull-in' that settles (no zoompan: it shakes)."""
    tr = c.get("transition", spec.get("transition", "pull_in"))
    if tr == "none":
        return None
    if k == 0:
        z, dur = spec.get("opener_zoom", 0.10), spec.get("opener_zoom_dur", 0.7)
        return f"1+{z}*(1-pow(1-min(t/{dur},1),2))"          # ease-out 1 -> 1+z, then hold
    z, dur = spec.get("pull_in_zoom", 0.18), spec.get("pull_in_dur", 0.28)
    return f"1+{z}*pow(1-min(t/{dur},1),2)"                  # starts 1+z, eases back to 1


# ---------- video: one segment per clip ----------
segs = []
revealed = {}
for k, c in enumerate(clips):
    revealed[c["slot"]] = c["label"]
    png = tmp / f"ov{k}.png"
    overlay_png(dict(revealed), png)
    a, b = c["in"], c["out"]
    d = b - a
    cw, chh = c.get("crop_w", 608), c.get("crop_h", 1080)
    cx = c.get("crop_x", 656)
    cy = c.get("crop_y", 0)
    pre = c.get("pre_vf")  # optional filters on the raw source, e.g. delogo for an AI watermark
    ze = zoom_expr(k, c)
    zf = (f",fps=30,scale=w='trunc({W}*({ze})/2)*2':h='trunc({VH}*({ze})/2)*2':eval=frame:flags=bicubic,crop={W}:{VH}") if ze else ""
    extra_in, mk = [], ""
    if c.get("marker"):  # red arrow / circle on the hook clip (user rule 2026-12-11)
        mpng = tmp / f"mk{k}.png"
        marker_png(c["marker"], mpng)
        extra_in = ["-loop", "1", "-t", f"{d}", "-i", str(mpng)]
        t0, t1 = c["marker"].get("from_t", 0), c["marker"].get("to_t", min(d, 2.0))
        mk = f";[vm][2:v]overlay=0:0:enable='between(t,{t0},{t1})'"
    fc = (
        f"[0:v]{pre + ',' if pre else ''}crop={cw}:{chh}:'{cx}':{cy},setsar=1,split[a][b];"
        f"[a]scale={W}:{VH}:force_original_aspect_ratio=increase,crop={W}:{VH},boxblur=30:2,eq=brightness=-0.08[bg];"
        f"[b]scale={W}:{VH}:force_original_aspect_ratio=decrease,scale=trunc(iw/2)*2:trunc(ih/2)*2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2{zf}[v0];"
        f"[v0]pad={W}:{H}:0:{BAR}:black[v1];[v1][1:v]overlay=0:0,fps=30" + ("[vm]" + mk + ",format=yuv420p[v]" if mk else ",format=yuv420p[v]")
    )
    out = tmp / f"seg{k}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{d}", "-i", c.get("src", src), "-loop", "1", "-t", f"{d}", "-i", str(png), *extra_in,
                    "-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "17", "-preset", "medium", str(out)], check=True)
    segs.append((out, d, a))
    print("seg", k, c["label"], f"{d:.2f}s")

lst = tmp / "list.txt"
lst.write_text("".join(f"file '{p.as_posix()}'\n" for p, _, _ in segs))
vid = tmp / "video.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)], check=True)
total = sum(d for _, d, _ in segs)

# ---------- audio ----------
# 1) original clip audio, concatenated, each with tiny fades to avoid clicks
inputs, parts = [], []
for k, (_, d, a) in enumerate(segs):
    if clips[k].get("audio"):  # pre-cleaned audio (e.g. music removed), starts at 0
        inputs += ["-t", f"{d}", "-i", clips[k]["audio"]]
    else:
        inputs += ["-ss", f"{a}", "-t", f"{d}", "-i", clips[k].get("src", src)]
    g = clips[k].get("orig_gain", 1.0)
    parts.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},apad,atrim=0:{d:.3f},afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03[o{k}]")  # pad/trim so a short cleaned-audio file can't shorten the Short
n0 = len(segs)
fc = ";".join(parts) + ";" + "".join(f"[o{k}]" for k in range(n0)) + f"concat=n={n0}:v=0:a=1[orig]"
# 2) SFX
sfx = list(spec.get("sfx", []))
starts, acc = [], 0.0
for _, dd, _ in segs:
    starts.append(acc); acc += dd
if spec.get("auto_swoosh", True):  # swoosh on every clip change + the opener zoom (user rule 2026-12-11)
    sw = spec.get("swoosh", {"file": "whoosh.wav", "gain": 0.45})
    sfx += [{"file": sw["file"], "at": max(0.0, st - 0.12), "gain": sw.get("gain", 0.45)} for st in starts]
sys.path.insert(0, str(ROOT / "scripts"))
for k, c in enumerate(clips):  # one AI voice line per clip (skip clip 1), free ElevenLabs (user rule 2026-12-11)
    if c.get("voice"):
        from eleven_tts import tts
        vf = tts(c["voice"], c.get("voice_id", spec.get("voice_id", "pNInz6obpgDQGcFmaJgB")))
        sfx.append({"path": str(vf), "at": round(starts[k] + c.get("voice_at", 0.4), 2), "gain": c.get("voice_gain", spec.get("voice_gain", 1.1))})
idx = n0
mix = ["[orig]"]
for j, s in enumerate(sfx):
    f = s.get("path") or str(ROOT / "assets/sfx" / s["file"])
    inputs += ["-ss", f"{s.get('from', 0)}"] + (["-t", f"{s['len']}"] if "len" in s else []) + ["-i", f]
    delay = int(s["at"] * 1000)
    fc += (f";[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={s.get('gain', 1.0)},"
           + (f"afade=t=out:st={max(0.01, s['len'] - 0.08):.2f}:d=0.08," if "len" in s else "")  # no len = play the whole sound (user rule: never cut SFX off)
           + f"adelay={delay}|{delay}[s{j}]")
    mix.append(f"[s{j}]")
    idx += 1
# 3) music bed
if spec.get("music"):
    m = spec["music"]
    inputs += ["-ss", f"{m.get('from', 0)}", "-t", f"{total}", "-i", str(ROOT / "assets/sfx" / m["file"])]
    fc += f";[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,{m.get('af', '') + ',' if m.get('af') else ''}volume={m.get('gain', 0.12)},afade=t=out:st={total-0.6:.2f}:d=0.6[mus]"
    mix.append("[mus]")
    idx += 1
fc += f";{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,loudnorm=I={spec.get('lufs', -14)}:TP=-1.0:LRA=11,aresample=48000[aout]"
aud = tmp / "audio.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[aout]", "-t", f"{total}", "-c:a", "aac", "-b:a", "192k", str(aud)], check=True)

out = spec["out"]
Path(out).parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(aud), "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", out], check=True)
print("wrote", out, f"{total:.1f}s")
