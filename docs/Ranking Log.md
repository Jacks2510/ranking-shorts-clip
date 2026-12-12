---
tags: [ranking-shorts, log]
---
# Ranking Shorts — Work Log
Everything I do on Ranking Shorts goes in this note, newest entry last. Related notes in this folder: [[FOLLOW THIS TO CREATE THESE CLIPS]] · [[MAIN]] · [[Content and UI References]] · [[Sound Effects Library]] · [[Scouting Algorithm]] · [[Rank01 - School Fails]]

## 2026-12-02 — Rank01 (school fails), scouting phase
**Your request:**
- Source: https://www.youtube.com/watch?v=O5d2oGE4CVo ("STUDENTS FALL DOWN DURING PEP RALLY | BACK TO SCHOOL FAILS", Funny Vines, 11:12).
- You picked the first clip: the hallway **sprinklers**, around 0:30–0:32. The Short must **open on it, with the kid falling on the floor**.
- I scout the rest of the clips.
- Add sound effects based on your references.
- Start a scouting algorithm from what you like.
- **Don't render yet.** Run the picks by you first.
- Log everything in this folder.

**What I did:**
1. Read the vault again, including all of Ranking shorts:
   - FOLLOW THIS: the 100-point table, the hook override, the title format, abrupt cuts only after out-of-pocket moments, keep the original audio, ClipFlicks / @BestRanks-3.
   - MAIN: the reference channels and the 6 reference Shorts.
   - All 32 screenshots in Content and UI References.
2. Took format notes from the screenshots:
   - Black top bar with a 2-line title, "Ranking [Superlative] [Topic] [Moments/Fails]". The superlative or topic words are colored (red, yellow or orange) and the rest is white, in a heavy sans font.
   - A numbered list 1–5 or 1–7 down the left edge. Each number has its own color (gold, silver, bronze, then red, blue, green and so on) in a big outlined font.
   - When a clip plays, its slot fills in with a short caption plus an emoji ("Bro fell in acid", "Bone ❌ Gone ✅", "whose fault 🤔", "calculated 💀"). Some channels use "[Level N]" in place of captions.
   - The video fills the frame under the title bar (9:16).
3. Downloaded the source to `jackson-video-repo/inbox/rank01/src.mp4` (1920×1080, 23.98 fps). It's an 11-minute compilation of vertical phone clips letterboxed with a blurred fill.
4. Ran scene detection: 86 cuts, stored in `inbox/rank01/scenes.txt`. Started a whisper transcript.
5. Made a timestamped contact sheet of the whole video (a frame every 2 s) and watched all of it.
6. Sent 7 of your reference Shorts to vidIQ's Short-watcher, asking for every sound effect and music cue (70 credits). The results go into [[Sound Effects Library]].
7. The transcript showed that the source's **first clip (0:00–0:07) is "We actually put a hole in the floor"**: a kid hurdles the trash cans and his foot goes through the floor tile. That's the "kid falling through the floor" opener you described. The sprinkler clip is 0:29.95–0:40.9. It opens on a kid lying in ceiling debris, then the hallway floods and everyone sprints through.
8. Checked every scene in 10-frame rows: about 40 segments, about 20 real candidates. Re-checked the uncertain ones at 4 fps (exercise ball, book tower, hoverboard, chicken fight, sprinkler start).
9. Got back all 7 vidIQ reference analyses and found YouTube links for 28 sounds → [[Sound Effects Library]].
10. Scored every candidate with your table and built the lineup → [[Rank01 - School Fails]].
11. Started [[Scouting Algorithm]] v0.1: a 5-step method plus a "Learned from you" table that turns your feedback into scoring weights.
12. Sent you the lineup for approval. **Nothing rendered, nothing on Buffer.**

**Open question for you:** did you mean the floor-hole kid (0:00) opens and the sprinklers come second? Or is the kid in the ceiling debris at the start of the sprinkler clip the one you meant?

## 2026-12-02 — Rank01 round 1 feedback, then render
**Your verdict:**
> "most of these suck… use … pepsi can at around 6:23, … climbing over the desks and falling at around 320, instead of hurdle faceplant, chicken fight suplex. all others r fine… make the video."

- Logged in [[Rank01 - School Fails]] (feedback plus the final lineup).
- Wrote **Pattern analysis** and the **v0.2 weights** in [[Scouting Algorithm]]. The main finding: **you like out-of-place absurdity at school (a dumb plan where the building or objects betray them), and you don't like generic sport or horseplay falls.**
- I'm building the video now.

## 2026-12-02 — Rank01 v1 rendered
**Your extra instruction mid-build:**
> "https://www.youtube.com/watch?v=DogH-RgansQ use these sound effects more, the vine boom should be your most used one, almost every clip"

- That video ("Top 5 Meme Sound Effect", 9 s) has 4 sounds. I split them into `assets/sfx/pack_*.wav`: **laugh track** (0.2–1.95 s), **vine boom** (1.95–3.25 s; it matched our library vine boom at 0.99), **"GET OUT!"** (3.25–6.65 s) and an **upbeat music sting** (6.7–9 s). See [[Sound Effects Library]].
- **Vine boom placement:** on the exact contact frame of every clip (6 total): floor tile at 2.65 s, sprinkler debris at 6.95, Pepsi faceplant at 19.3, desks hit the floor at 26.0, hoverboard at 31.95, book tower at 38.7.

**How the video was built:**
- New renderer: `jackson-video-repo/scripts/rank_render.py`. Spec: `specs/rank01/rank01.json`.
  - 1080×1920. A 300 px black title bar: "Ranking Worst" in white, "School Fails" in red (#FF3B3B), Montserrat Black 96.
  - Each phone clip is cropped from the source (x=656, 608×1080), fit to 1080×1620, over a blurred, darkened fill.
  - The landscape desk clip uses a moving crop: x=1080 while she crawls, then x=560 after the camera whip at 4.4 s, hidden in the blur.
  - A numbered list 1–6 on the left (gold, silver, bronze, red, blue, green; Montserrat Black 104 with a black stroke). Each label appears as its clip starts and stays, with color emoji from Segoe UI Emoji.
- **Audio:**
  - Original clip audio always kept.
  - 20 SFX timed to frames.
  - Monkeys Spinning Monkeys bed at 0.10 gain.
  - loudnorm −14 LUFS (measured −14.1), true peak −1.
- **Impact frames** (checked at 0.1 s): floor 2.2, Pepsi 385.7, desks 204.6, hoverboard 332.85, books 221.3.
- **SFX per clip:**
  1. Hole: slide whistle, metal pipe, vine boom, laugh.
  2. Sprinklers: vine boom, "wait wait wait", laugh.
  3. Pepsi: "I got this", cartoon slip, vine boom, Tom scream.
  4. Desk: "hold up wait a minute", bonk, vine boom, oof.
  5. Hoverboard: vine boom, Lego Yoda.
  6. Books: Skyfall "this is the end" stinger, vine boom, emotional damage.
- **Output:** `jackson-video-repo/exports/rank/rank01-school-fails_v1.mp4`, 41.0 s. **Sent to you for review. Not on Buffer.** It goes to ClipFlicks (@BestRanks-3) only after you approve.

## 2026-12-02: Rank01 v2 (your feedback on v1)
Your feedback: "never use emotional damage ever", "the text is too big on the sides", "add the music (o4q1xn51zAw)", and read the WHOLE vault first.
- Re-read the entire vault: Welcome, Clip Studio, Ranking shorts, Tools, all of Shorts Clipping Research (Index + 50 channels) and the **screenshots** in [[Content and UI References]].
- **Emotional damage was removed** and is banned for good (see [[Sound Effects Library]]).
- **List text shrunk to match your reference screenshots:**
  | | Was | Now |
  |---|---|---|
  | Numbers | 104 px | 70 px |
  | Labels | 58 px | 40 px |
  | Row step | 175 | 135 |
  | List start | — | 40 px under the title bar |

  The list now sits in the top half of the frame, like the references.
- **Music bed:** the o4q1 page credits only "Original Sound". Its key profile matches Monkeys Spinning Monkeys shifted **up 5 semitones** (0.94 correlation, same tempo family). I used Monkeys +5 semitones at the same tempo, at gain 0.45, so it's clearly audible under the whole Short. Before, it was 0.10 and inaudible.
- `scripts/rank_render.py` now takes `num_size`, `label_size`, `list_top` and `list_step`, plus a music `af` filter.
- Output: `exports/rank/rank01-school-fails_v2.mp4`, 41.0 s, −14.7 LUFS. Sent for review. **Not posted.**

## 2026-12-02: Rank01 v3
You heard v2 and said: "remove that music, never use it again." **Monkeys Spinning Monkeys is banned permanently** (see [[Sound Effects Library]] and [[Scouting Algorithm]]). v3 = v2 with no music bed: `exports/rank/rank01-school-fails_v3.mp4`, 41.0 s, −14.4 LUFS. Sent for review. Not posted.

## 2026-12-02: Rank01 v3 approved and queued
- You approved it and asked for the upload. I made [[Ranking Rules]], the master rules page.
- **Buffer post** `6b1099a4b5555591eda339d3` on **ClipFlicks** (channel `6b0e3bff8541f09ecb021767`):
  - YouTube Short, title "Ranking Worst School Fails 😭 #shorts"
  - Comedy category, public
  - Added to the queue: **due 2026-12-02 8:48 PM ET** (01:48Z)
- Upload route: vidIQ localFile upload → Buffer create_post.
- **Your rule:** keep analysing reference videos in depth, at least as much as before.

## 2026-12-02: Rank02 v1 (Skate Fails)
You picked 8 clips from 3 sources. Built and sent for review. Details are in [[Rank02 - Skate Fails]].
- **Lesson:** FailArmy countdown videos have the rank number in the top-left. Find each number by contact-sheeting the scene cuts near the end.
- **Lesson:** u5_k-style compilations sit on a black background, and ffmpeg scene detection misses their cuts. Use frame-difference instead.

## 2026-12-02: Rank02 approved and queued
Buffer post `6b109e9537ad1221ca0a79c6` on ClipFlicks, "Ranking Worst Skate Fails 💀 #shorts", 2026-12-03 10:00 AM ET.
- **Lesson:** Buffer's queue can put two posts in the same slot. Check `dueAt` after every create_post and space them out.
- **Lesson:** get the exact byte count with `wc -c` before calling the vidIQ localFile upload. Never guess it.

## 2026-12-02: Reference channel research
- **Your ask:** "review everything i sent you into the vault" → [[Your Instructions Log]]. "Research the good ranked shorts channels, especially their SFX" → [[Reference Channels Research]].
- **Done:**
  - Listed every Short from mrchillllllll, sunsolotl and ItsRankVault by views (`data/`).
  - vidIQ analysed 5 top Shorts (76M–169M) second by second.
  - Added 21 new SFX to [[Sound Effects Library]] and section 6b to [[Ranking Rules]].
- **Key findings:**
  - 4 of 5 top Shorts have no music.
  - Screaming goat is the most common sound.
  - Voice-line memes plus captions; hard cut 0.1–0.5 s after the payoff; non-linear order.
  - 18–34 s long. **Ours run long (41 s, 56 s).**
- **Blocked:** vidIQ credits ran out, so ItsRankVault amjeClv6zyg (13M) wasn't analysed.
- **Your rule:** no subtitles or captions unless ~200M+ view references use them. Added to [[Ranking Rules]].
- **Update:** the 200M exception is gone. **Never use subtitles.**

## 2026-12-06: Rank03 v1 (Pet Fails)
- You gave 7 sources (animal fails).
- The cat-into-fan clip opens, as you asked.
- I scouted the goats and the extras and ranked everything with the rubric. Details: [[Rank03 - Pet Fails]].
- 7 clips, 33.0 s, SFX on every clip, 7 new meme sounds added.
- **Sent for review. Not on Buffer.**

- 2026-12-06: Rank03 v2. The chicken clip was swapped for the kid knocked off a golden retriever. Sent for review.

## 2026-12-06: Rank03 sent to Buffer
Draft `6b15b269584d9bf481ee2cd1` on ClipFlicks, "Ranking Dumbest Pet Fails 💀 #shorts", thumbnail frame 13.8 s. Saved as a draft because queueing was blocked. You add it to the queue from Buffer.

## 2026-12-06: Channel banner "Best Ranks"
- `Renders/best_ranks_banner.png` and `.jpg`, 2560x1440. Upload the jpg: it is under the 6 MB YouTube limit.
- **Design** (matches the Shorts style):
  - Dark purple glow background with faint diagonal stripes in the rank colors.
  - Giant faint 1, 2 and 3 in gold, silver and bronze.
  - "BEST" in gold and "RANKS" in white, Montserrat Black with a glow, a trophy on each side.
  - A red pill underneath: "RANKING THE INTERNET'S WILDEST FAILS".
- All the text and the trophies sit inside the 1546x423 safe area that every device shows.

- 2026-12-06: **Feedback:** "I got this" is overused (Rank02 and Rank03 had 2–3 each). Capped at once per Short, irony sounds rotate. Added to [[Ranking Rules]] section 6.
- 2026-12-06 Rank04 Ranking Craziest Trampoline Fails v1 (26 s, 7 clips) sent for review. See [[Rank04 - Trampoline Fails]].
- 2026-12-06 Rank04 approved, Buffer draft 6b16157bc706e62d5620a95b (ClipFlicks, AI label off).
- 2026-12-07 Rank05 Ranking Worst Snowboarding Fails v1 (37.4 s, 7 clips) sent for review. See [[Rank05 - Snowboarding Fails]].
- 2026-12-07 Rank05 v2: music stripped (Demucs), +13 SFX. Sent for review.
- 2026-12-07 Rank05 v3: SFX 30% quieter, 8 fewer (32). Sent for review.
- 2026-12-07 Rank05 v3 approved by you. Not posted yet.
- 2026-12-07 Rank05 Buffer draft 6b1780cafefd84487b3d4cb9 (ClipFlicks, AI label off).
- 2026-12-09 Rank06 Ranking Most Painful Ball Fails v1 (23.9 s, 7 clips): clean + QKThr versions sent for review. QKThr is copyrighted (Content ID); safe route = add it in the YouTube app. See [[Rank06 - Painful Ball Fails]].
- 2026-12-09 Rank06 v2: baseball-only ending (camera smash #2, dad groin hit #1), 24.2 s, clean + QKThr versions sent for review.
- 2026-12-09 Rank06 v3: football clip swapped for AFV 0:14 tee-ball dad hit (all baseball now), 22.3 s, both versions sent.
- 2026-12-09 Rank06: user posting clean v3 manually with QKThr added in the YouTube app; title/description in the Rank06 note.
- 2026-12-10 Top-channel research done: MrPurifiedWater (6B) leads; key gaps vs ours are clip length (7-11 s vs 3-4 s), total length (30-49 s vs 22-25 s) and music beds. See [[Top Channels Research 2026-12]].
- 2026-12-10 Rule: ranking Shorts max 35 s, aim 25-35 s (user).
- 2026-12-10 Rank07 Ranking Funniest Basketball Moments: opener (chair-launch dunk) approved; v1 (29.8 s, 7 clips) sent for review. Not posted. See [[Rank07 - Funniest Basketball Moments]].
- 2026-12-10 Rank07 v2: NBA clips (360, Ja jump) swapped for FailArmy backboard collapse + human-hurdle dunk crash. 28.5 s, sent for review. Not posted.
- 2026-12-10 Rank07 v3: Rush B and Chair assist swapped (Rush B opens). Sent for review. Not posted.
- 2026-12-10 Rank07 v3 approved by user. Not posted.

## 2026-12-11: Rank08 Ranking Top Waterslide Moments — scouting phase
**Your request:** scout 7 clips for "Ranking Top Waterslide Moments" and learn scouting.

**Approved (5):**
- `_1iObgKLMVU` 0:03–0:15 — big guy belly-slides and launches into pool
- `Q1pduvp4hsI` ~2:32–2:37 — guy thrown up the side wall of a curvy slide (wall ride)
- `Q1pduvp4hsI` ~0:33–0:37 — homemade slip-n-slide ramp launch past kiddie pool
- `Q1pduvp4hsI` ~0:38–0:43 — dog sliding (user picked as replacement)
- `Zskc2hYfLQ4` ~8:25–8:31 — kid slides into a group and bowls them over

**Rejected (3):**
- `orlAFMeuJzo` — mat crash at bottom (plain bottom-of-slide collision)
- `K8pdGw8macI` — kid flips off inflatable slide (blurry, low quality)
- `Y8qfRToirPI` — multi-lane slide wipeouts (far away, small)

**Proposed replacements (pending):**
- `Q1pduvp4hsI` 2:52–3:02 — giant wooden backyard ramp shoots guy over pool into mud
- `Q1pduvp4hsI` 3:24–3:39 — slide into kiddie pool then tumbling across grass

**Method:** yt-dlp ytsearch with view counts, yt-dlp heatmap (most-replayed) peaks for compilations, then 1 fps timestamped contact sheets. Skipped POV ride videos, TV drama, and news about deaths.

**Learned and added to [[Scouting Algorithm]]:**
- Launches and absurd outcomes beat ordinary collisions; drop payoffs that are far away or blurry.
- YouTube heatmap peaks found 3 of 5 approved picks: use them first on compilations.
- Added heatmap step and Windows ffmpeg drawtext fontfile note to Step 1.

Details in [[Rank08 - Waterslide Moments]].
## 2026-12-11: Rank08 Ranking Top Waterslide Moments v1
**Built and sent for review.** Not on Buffer.
- **Spec:** specs/rank08/rank08.json
- **Output:** exports/rank/rank08-waterslide-moments_v1.mp4
- **Length:** 30.9 s, -15 LUFS, 33 SFX
- **Title:** Ranking Top / Waterslide Moments (topic color #2FB8FF)
- **Order:** 7 Ran outta slide 💀 (ai_hook 5.5-10.5, delogo), 6 Ramp betrayal 😭 (Q1pduvp4hsI 32.0-35.5), 5 Doggo yeet 🐕 (Q1pduvp4hsI 37.6-40.3, crop), 4 Strike 🎳 (Zskc2hYfLQ4 from 500s 3.5-7.0), 3 Wall rider 🧱 (Q1pduvp4hsI 148.8-151.8, Demucs vocals), 2 Human torpedo 🚀 (_1iObgKLMVU 8.0-14.2), 1 Missed the pool 💀 (Q1pduvp4hsI 174.5-181.5, Skyfall stinger)
- **Opener:** "I got this" SFX at 0.0 (user request — one use this Short)
- **Renderer:** rank_render.py per-clip pre_vf (delogo); run with PYTHONIOENCODING=utf-8
## 2026-12-11: Top 5 viral Shorts study
- Analyzed the 5 most-viewed ranking Shorts from the last 6 months (4 of 5 are mrpurifiedwater). Findings and pending proposals: [[Top 5 Viral Shorts 2026-12]].

## 2026-12-11: Rank11 scouted
- [[Rank11 - Craziest Car Fails]]: 6 picks plus 5 alternates sent for approval.
- Rank11 v1 rendered (44 s, 5 clips); waiting for review.
- Rank11 v1 rejected (clips). Studied 2 sourcing tutorials: [[Sourcing Tutorials Notes 2026-12]]. 7 proposed changes are waiting for your OK.
- 2026-12-11: you adopted all 7 tutorial changes; competitor-outlier topics are now section 0 of [[Ranking Rules]].

## 2026-12-11: renderer upgrade (free)
`scripts/rank_render.py` now does the 4 tutorial features. Backup: `scripts/rank_render.bak_2026-12-11.py`. Test spec: `specs/rank11/_test_upgrade.json`.
- **Medal numbers** (default): white fill, gold/silver/bronze stroke for 1-3, blue for 4+. `"num_style": "fill"` brings back the old look.
- **Transitions** (default on): smooth zoom-in on the opener, quick "pull-in" at every other clip, and an automatic whoosh at each clip start. Turn off with `"auto_swoosh": false` or `"transition": "none"`. Tune with `pull_in_zoom`/`pull_in_dur` and `opener_zoom`/`opener_zoom_dur`.
- **Red arrow or circle:** on a clip, `"marker": {"x":430,"y":1060,"from":"tr","to_t":1.8}` (output-frame pixels; the tip points at x,y). Use `"type":"circle","r":120` for a circle.
- **AI voice line:** on a clip, `"voice": "line"`, plus `voice_at` (seconds into the clip, default 0.4) and `voice_gain`. Uses `scripts/eleven_tts.py`: free ElevenLabs, premade voice "Adam", flash model, cached in `assets/voice_cache/` so re-renders cost no credits. Skip clip 1.
- Tested: all 4 voice lines transcribed in the output, and the frames show the arrow, zooms and medal numbers.
- Rank11 pivoted to Road Rage; 5 picks sent for approval.
- Rank11 Road Rage v1 rendered (44.5 s); waiting for review.
- Rank11 Road Rage v2: real clip sound restored (no silent clips).
- Rank11 Road Rage v3: reordered per you (Is that all #2, crowbar #1).
- Rank11 Road Rage v4: play order bike, Is that all, biker, crowbar, parking last.
- Rank11 Road Rage v5: house crash + Little Caesars replace the 2 weak clips.
- Rank11 Road Rage v5 drafted in Buffer (ClipFlicks) 6b1cc31ee4127730e13c7887.
