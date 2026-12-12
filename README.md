# Ranking Shorts Kit

Everything needed to make the **"Ranking ___"** YouTube Shorts for **ClipFlicks** (handle `BestRanks-3`) the same way they're made now. Every video is 6 real clips counted down from #6 to #1 under a numbered list, with a short AI voice line on most clips.

Example output: `specs/examples/rank13.json` → "Ranking Craziest Animal Sounds" (30 s).

**Read [`docs/Ranking Rules.md`](docs/Ranking%20Rules.md) before every video.** It's the owner's full rulebook, and their feedback gets added there. This README is the how-to; the rules file is the why.

---

## 1. Setup (once, Windows)

Install these tools and make sure they're on PATH:
- Python 3.10+
- ffmpeg/ffprobe
- yt-dlp
- Node.js (YouTube downloads need `--js-runtimes node`)
- Git Bash (the `.sh` scripts)

```powershell
pip install -r requirements.txt
```

Keys go in environment variables. **Never put them in this repo.** Both services are free tier; nothing here costs money.

| Variable | What it's for |
|---|---|
| `ELEVENLABS_API_KEY` | AI voice lines (free tier). Cached in `assets/voice_cache/`, so a re-render costs no credits. |
| `BUFFER_API_KEY` | Saving the finished Short as a Buffer draft. |

```powershell
[Environment]::SetEnvironmentVariable("ELEVENLABS_API_KEY","<your key>","User")
```

The renderer draws emoji with `C:/Windows/Fonts/seguiemj.ttf`. On Mac or Linux, change `EMOJI` at the top of `scripts/rank_render.py`.

## 2. The workflow (follow it in order)

### Step 1: Pick the topic from a competitor outlier
Don't invent topics. Find a competitor Short that did **3x or more of its channel's median**, and make our own version of it.
```powershell
python tools/outliers.py @mrpurifiedwater @sunsolotl @tinyranks @zappyranker
```
If the owner hands you a topic, still check whether a competitor did it, and how well.

Title format: **Ranking (Superlative) (Topic) (Moments/Fails)**, e.g. "Ranking Craziest Animal Sounds". The topic words get colored and "Ranking" stays white.

### Step 2: Scout clips, mostly on TikTok
- Search `site:tiktok.com <topic words>` (e.g. "camel noise", "tiger roar up close"). Use direct `/video/` links; TikTok's discover pages can't be scraped.
- After TikTok, try niche subreddits, then YouTube (used less, still allowed).
- **Originals only.** No compilations, reaction or streamer channels, photo slideshows, or narrated channels. The moment has to happen **on camera**, filling a vertical phone frame. Repost pages (pubity, etc.) are a last resort.

```powershell
sh tools/download.sh inbox/rank14/raw "https://www.tiktok.com/@user/video/123" "https://www.tiktok.com/@user/video/456"
```
TikTok sometimes answers "Unexpected response" or "IP blocked". The script retries once after 15 s; try again later for the rest. **Never use `--impersonate` or any other bot-detection bypass.**

### Step 3: Find each clip's moment
```powershell
python tools/sheet.py inbox/rank14/raw
```
- Open `sheet.jpg` (one row per clip) and read the printed loudness peaks (`time(dB)`).
- Pick the window where the thing **visibly happens on screen**. A loud moment where nothing happens on screen is useless (lesson from Rank13: the shoebill "clatter" clip showed a still bird).

### Step 4: Cut candidates and send them all for picks before building anything
Write a `list.txt` (`id file start end name`), then:
```powershell
python tools/cut.py list.txt inbox/rank14/raw exports/rank/rank14_candidates
```
Send every candidate to the owner with a short table (moment, views) and your suggested order. They pick, often after a few rounds; their picks and order always win. **Clips they supply play first.**

**Ordering:**
- Score each clip on the 100-point table in the rules.
- #1 is the best clip and the **longest**.
- The opener needs the strongest hook.
- In mixed-mood topics, alternate scary and funny.

### Step 5: Check for baked-in music
```powershell
python tools/music_check.py inbox/rank14/*.mp4
```
Loud bass **and** drums mean there's a music bed. Use the vocals stem or drop the clip.

### Step 6: Write the spec and render
Copy `specs/examples/rank13.json` to `specs/rank14/rank14.json` and edit it. Fields are in section 3.
```powershell
python scripts/rank_render.py specs/rank14/rank14.json
```

**Check before sending:**
- **Frames:** grab frames at each clip boundary. Look for leftover source text, empty frames, and the subject leaving the frame (trim `out`).
- **Loudness:** `ffmpeg -i out.mp4 -af ebur128 -f null -` should be about -14 LUFS.
- **Length:** 25-45 s, hard cap 45.
- **Voice lines and SFX must never cover the payoff sound.** Put them in quiet gaps using the loudness numbers from step 3.

Send the render to the owner and **wait for approval.** Revisions are normal; save each new version as `_v2`, `_v3`, and so on.

### Step 7: Buffer draft (only after they say "draft it")
1. Host the mp4 for free on vidIQ: call the `vidiq_video_upload` tool with `localFile`, run the command it returns (or `sh scripts/vidiq_upload.sh /c/path/file.mp4 BYTES URL video/mp4 UPLOAD_ID`, with the path written as `/c/...`), then call it again with the `uploadId` to get `videoUrl`. The link expires in about 7 days.
2. Create the draft:
```bash
python scripts/buffer_draft.py draft --channel 6b0e3bff8541f09ecb021767 \
  --title "Ranking Craziest Animal Sounds 😳 #shorts" --text "Which one got you? #animals #ranking #shorts" \
  --video-url "<videoUrl>"
```
The script always sets draft only, Comedy, public, not made for kids, **notifySubscribers false**, and **isAiGenerated false** (never turn the AI label on). ClipFlicks is the only channel ranking videos go to.

### Step 8: Log it
Add the video to `docs/Ranking Log.md`: topic source, clips with sources and views, the owner's feedback, the version they approved, and the Buffer draft. New rules from their feedback go into `docs/Ranking Rules.md` the same day.

## 3. Spec reference (`rank_render.py`)

**Top level:**

| Key | Meaning |
|---|---|
| `title` | Lines of `[text, color]` runs, e.g. `[[["Ranking Craziest","white"]],[["Animal Sounds","#FFB347"]]]` |
| `title_size`, `num_size`, `label_size` | Text sizes (84 / 70 / 40) |
| `slots`, `list_top`, `list_step` | Number of ranks, list position, row spacing |
| `lufs` | Loudness target (-14) |
| `out` | Output mp4 path |
| `clips` | Play order, top to bottom. Each clip names its own `slot`, so the hook can show #1 first and then count 6→2. |
| `sfx` | `[{file, at, gain}]`. `at` is the absolute output time; files come from `assets/sfx/`. **No `len`:** sounds always play in full. |
| `auto_swoosh` | Default true: a whoosh on every clip change. |

**Per clip:**

| Key | Meaning |
|---|---|
| `src`, `in`, `out` | Source file and trim (seconds) |
| `slot`, `label` | Rank number and the 1-3 word joke label with an emoji (rage-bait labels are fine) |
| `crop_w`, `crop_h`, `crop_x`, `crop_y` | Crop in source pixels. Use it to cut off the source's captions and watermarks. |
| `pre_vf` | ffmpeg filters on the raw source before the crop, e.g. `delogo=x=..:y=..:w=..:h=..:enable='between(t,0.4,3.7)'` to blur text that only shows for a while |
| `voice`, `voice_at` | One AI line, spoken at `voice_at` seconds into the clip. **Skip clip 1.** Spoken only, never shown as a caption. |
| `voice_id` | Optional per-clip ElevenLabs voice |
| `marker` | Red arrow on the hook: `{x, y, from, to_t}` |
| `audio`, `orig_gain` | Replace or scale the clip's own audio (e.g. a Demucs vocals stem) |

## 4. Hard rules (short version; the full list is in `docs/Ranking Rules.md`)
- Always keep the clip's original audio. Never leave a clip silent.
- **No subtitles or captions**, no music beds, and no "Emotional damage" or "Monkeys Spinning Monkeys".
- Fewer SFX: the vine boom on most clips, otherwise only on key moments. "I got this" at most once per Short.
- **Blur or crop the source's on-screen text and logos.**
- Never cut before the funniest part or the reaction; hard-cut right after it.
- 9:16, 1080×1920, at most 45 s.
- Don't play audio on the owner's PC, and don't open YouTube or TikTok in a browser to watch. Use yt-dlp plus frame sheets.

## Layout
```
scripts/  rank_render.py (renderer), eleven_tts.py (voice + cache), buffer_draft.py, vidiq_upload.sh
tools/    outliers.py, download.sh, sheet.py, cut.py, music_check.py
assets/sfx/  the meme SFX used so far (see docs/Sound Effects Library.md for when to use each)
brand/fonts/ Montserrat Black (SIL OFL)
specs/examples/  rank12 (Cutest Baby Responses), rank13 (Craziest Animal Sounds)
docs/     Ranking Rules, Scouting Algorithm, Sound Effects Library, Content and UI References, Ranking Log
inbox/, exports/  your downloads and renders (git-ignored)
```
