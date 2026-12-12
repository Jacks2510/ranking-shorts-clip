---
tags: [ranking-shorts, rules, master]
updated: 2026-12-02
---
# Ranking Shorts: Master Rules
Every rule I've learned, in one page: from [[FOLLOW THIS TO CREATE THESE CLIPS]], your feedback, and the reference analysis. **Read this before every ranking Short**, then the rest of the vault. I add each new piece of feedback here the same day.
Related: [[Ranking Log]] · [[Scouting Algorithm]] · [[Sound Effects Library]] · [[Content and UI References]] · [[Rank01 - School Fails]]

## 0. ⭐ Topics: copy competitors' outliers (your rule, 2026-12-11; emphasized)
- **Every topic starts from a competitor Short that beat that channel's own average.** Don't invent topics.
- How: keep the competitor list in [[Top Channels Research 2026-12]] (mrpurifiedwater, sunsolotl, zappyranker, tinyranks, RankZilla and others). Pull each channel's recent Shorts with yt-dlp (views plus date), compute the channel median, and flag Shorts at **3x the median or more** (a stronger outlier ranks higher). Prefer recent ones (last 30-60 days).
- Make our own version of the outlier: same topic and angle, our own clips. Channels copy each other's winners all the time ("Cameraman Never Dies": 5.6M → copied by RankZilla for 9.7M).
- If you hand me a topic, still check whether a competitor outlier exists for it, and use its clips as leads (reverse image search, below).

## 1. Process (in order)
1. Read this page first, then only the notes the job needs (e.g. [[Sound Effects Library]], [[Content and UI References]] when doing UI). Not the whole vault; you switched this on 2026-12-02 to save usage.
2. **Study the references in depth every time.** Don't skimp on reference analysis. Log every new pattern, SFX and music track you find here and in [[Sound Effects Library]].
3. **Source organic originals** (your rule, 2026-12-11, from [[Sourcing Tutorials Notes 2026-12]]):
   - Look on **TikTok a lot more than YouTube** (your rule, 2026-12-12; YouTube stays, just used less): WebSearch with site:tiktok.com and creator pages, then yt-dlp the TikTok URL; never open TikTok in the pane. Then the niche subreddits (e.g. r/IdiotsInCars, r/instantkarma, r/Whatcouldgowrong), then YouTube.
   - **Reverse image search** frames from the competitor's outlier Short to find the original uploads and similar clips.
   - Only original uploads: **no compilations, no narrated or reaction channels, no counters or watermarks, no music beds.**
   - **Vertical phone clips** that fill the frame. Use CCTV or dashcam only when the action is close and unmistakable.
   - The moment has to happen on camera; never use aftermath-only shots.
   Then score every candidate harshly on the 100-point table (see 3). **Send the picks to you before building.**
4. Build, send it to you for review, and **wait for your approval.**
5. Only after approval: Buffer → **ClipFlicks (handle "BestRanks-3")**. Never any other channel.
6. Log everything: [[Ranking Log]], the Short's own note, this page.

## 2. Titles
- Use the format **Ranking (Superlative) (Topic) (Moments/Fails)**, e.g. "Ranking Worst School Fails".
- **Color the important words**, mainly the topic. "Ranking" stays white.
- Black title bar on top, 2 lines, heavy font.

## 3. Picking and ordering clips
| Criterion | Max |
|---|---|
| Funny | 25 |
| Viral potential | 25 |
| Hook strength | 20 |
| Emotional reaction | 15 |
| Context | 5 |
| Replay | 10 |

- Rank by total score. #1 is the best and is revealed last.
- **Hook override:** a clip with a hook score of about 20 *and* a total of 80+ opens the Short. A high hook score with a low total (around 60) does **not** open.
- **Clips you supply play first** (in your order), then my scouted picks, ranked up to #1 (your rule, 2026-12-07).
- You'll sometimes fix the opener yourself (Rank01: the hole in the floor). Your call always wins.

**What you like** (from Rank01):
- **Out-of-place absurdity:** a fail in a setting where it shouldn't happen (school, classroom, hallway).
- **A visible dumb plan, then the obvious consequence.**
- **Objects or the building failing** (the floor, desks, a book tower, sprinklers).
- **Teachers or authority figures failing.**
- **Group chaos:** everyone reacting.

**What you cut:**
- Generic sport falls in their own setting (a hurdle faceplant at a track meet).
- Random horseplay (a chicken-fight suplex).
- Loud is not the same as funny.

**Crazy-enough-to-rewind fails can go viral even without SFX** (ref ce8S5Mpy4VU).

- **Every clip must match the topic** (2026-12-09: a football clip in a baseball Short got called out). Ambiguous timestamps like "14 to 15" usually mean seconds (0:14-0:15); check both readings and pick the one that fits the theme.

## 3b. Length (your rule, 2026-12-10)
- **Hard cap 45 s. Aim for 35-45 s** (your rule, 2026-12-11; was 35 s). The extra time goes mainly to **#1, which gets 10-20 s** and is the longest, wildest clip. Other clips run 5-10 s. All 5 of the most viral Shorts are 33-46 s (see [[Top 5 Viral Shorts 2026-12]]).

## 4. Editing
- **9:16** (1080×1920), unless there's an extreme reason not to.
- **Always keep the original audio. You must be able to hear them talk.** If a clip already has music, keep it.
- **Never leave a clip silent** (your note, 2026-12-11). If a narrator or commentary has to go, keep the Demucs **no_vocals** stem (hits, engines, crowd) and only drop the narrator's voice.
- **Never cut before the funniest part or the reaction.** Hard-cut **right after** out-of-pocket moments (refs OoastJ9WXOs, uz97yOHqIKc; use these for cuts only, not the UI).
- Trim the setup tight. No choppy splices.
- **Blur out the source's on-screen text and logos** (your rule, 2026-12-11, later the same day; replaces "keep the source's text"). Use a blur mask or delogo over the text area.
- **Transitions:** a "pull-in" (quick zoom-in) transition plus a swoosh SFX at every clip change. **The opener gets a zoom-in plus a swoosh** (your rule, 2026-12-11). This is not the old zoompan shake from long videos; keep it short and smooth.
- **A small red arrow or circle** points at the action on the hook clip (your rule, 2026-12-11).

## 5. Ranking list UI (from your screenshots)
- Numbered list down the left. **5 at the bottom up to 1 at the top.** Number strokes: **gold for #1, silver for #2, bronze for #3, blue for #4 and #5** (your rule, 2026-12-11).
- **Keep it small:** numbers about **70 px**, labels about **40 px** at 1080 wide.
- The list sits in the **top half** of the frame, starting just under the title bar.
  - **v1's list was too big. You said it "takes up too much screen."**
- A slot's label appears when its clip starts and stays on screen.
- Labels are a 1–3 word joke plus an emoji, e.g. "Unc 😭✌️", "Desk ❌ Floor ✅", "Bro's flying", "Level 1". A label can be hit with an SFX the moment it appears.
- **Use rage-bait or deliberately wrong labels to drive comments** (your rule, 2026-12-11), e.g. call an obvious fail "Perfect parking ✅".

## 6. Sound
- **One short, funny AI-voice line per clip, skipping clip 1** (your rule, 2026-12-11), e.g. "That fish has brain damage now". Use the free ElevenLabs tier (no paid APIs). It's spoken only and never shown as a caption. This keeps the Short transformative for monetization.
- ⚠️ **Fewer SFX; clip audio leads** (your rule, 2026-12-11; replaces "lots of SFX, nothing goes 3 s without a sound" and the ~30 target below). The most viral Shorts barely add sounds. Put SFX only on the key moments (the impact, the irony beat, the #1 payoff), about 10-15 per Short. The vine boom goes on most clips, not all.
- Every clip gets this pattern: **wind-up → impact on the exact contact frame → reaction.**
- **Don't overdo the SFX** (2026-12-07): 40 SFX in 37 s was too much. ~~Aim for about 30~~ (superseded 2026-12-11, see above). Gains: with the vine boom at gain ~1.0 and the others ~0.55–0.7.
- **The vine boom goes on most clips** (not required on every one since 2026-12-11), on the impact frame. Use the pack from DogH-RgansQ first.
- **Irony:** a happy or overconfident sound ("I got this", "happy happy happy") followed by disaster.
- The top clips can get a song stinger (e.g. the Skyfall end meme).
- ⚠️ **Stop overusing "I got this"** (your feedback, 2026-12-06: "you are spamming the same i got this sound effect"). Rank02 and Rank03 used it 2 or 3 times each.
  - Use it **at most once per Short**, and leave it out of most Shorts.
  - Rotate the irony sounds instead: "happy happy happy", kids' "YAAAY", "hold up wait a minute", "she was a fairy", a riser, a record scratch.
  - The same goes for any one meme SFX: never let a single sound carry the Short. **The vine boom is the only one allowed on every clip.**
- **2026-12-11: user wants "I got this" at 0.0 as the opener (it makes viewers stay); that counts as the one use.**
- ⛔ **Never cut off a sound effect** (your rule, 2026-12-11): every SFX plays its full length unless you say otherwise. No `len` trims; move a sound instead of shortening it.
- ⛔ **Banned forever:**
  - "Emotional damage" (banned 2026-12-02)
  - **Monkeys Spinning Monkeys** music (banned 2026-12-02 after you heard v2)
- **No music baked into clips either** (2026-12-07): check each clip with Demucs (bass/drums stems). Mute music-only clips, or keep only the vocals stem, and fill with more SFX.
- **Music beds:** no bed for now (you said no again on 2026-12-11, even though the top 5 Shorts use one). If music is needed, find a *different* track from the references and send it to you first.

## 6b. From the top-channel research (2026-12-02, see [[Reference Channels Research]])
- Proven by the 76M–169M Shorts. **Try these, pending your OK:**
  - 25–35 s, 5–6 clips
  - non-linear order: open mid-rank, #1 last and longest
  - hard cut 0.1–0.5 s after the payoff
- Voice-line memes are king:
  - screaming goat, "huh?", kids' "YAAAY" (irony)
  - "she was a fairy", Kung Fu yell, MJ "hee-hee", robot "oh no"
  - the vine boom still goes on most clips
- Optional extras:
  - pose-matched meme or stock photo cutaways (0.5–1 s)
  - an active list slot glowing orange
- ⛔ **Never use subtitles or captions** (no SFX captions, no "(LAST ONE GOT ME 😂)", no "POV: …" hooks). Your rule, 2026-12-02: "just dont use subtitles". No exceptions.
- Label style: slang or curiosity ("INSTANT REGRET", "PLAN WENT TOO WELL 💀", "WHAT'S THAT LIQUID ? 🧐") or the meme sound's words.
- Specific niche topics beat a generic "funniest moments" (ItsRankVault mostly gets ~77K).

## 6c. From the Dec 2026 top-channel research (see [[Top Channels Research 2026-12]]). Pending your OK, not rules yet
- #1 channel MrPurifiedWater (6B views): 30-49 s Shorts, 4-5 clips of 7-11 s each; 50 s+ halves views.
- Specific everyday topics, kids/parents especially; "Pt.2" sequels of winners.
- Music beds are common on the top Shorts (whole-video or bursts); ours has none.
- One-line hook under the title ("The last one is lovely 🥺") on Zappy.
- rankingcocoo (459M) was terminated: keep edits transformative.

## 7. Posting
- Only after your approval. Channel: **ClipFlicks / BestRanks-3** via Buffer.
- Never use secrets or cookies in the vault.

## 8. Ways of working
- Don't play audio or video on your PC (no YouTube in the browser pane). Use yt-dlp or vidIQ.
- Don't burn usage on side quests, like identifying a song endlessly. Ask instead.

## Change log
- 2026-12-12: **scout clips on TikTok a lot more than YouTube** (YouTube still allowed, just less).
- 2026-12-11: adopted all 7 tutorial changes ([[Sourcing Tutorials Notes 2026-12]]). **Topics = competitor outliers** (section 0, emphasized). Originals-only sourcing; blur the source's text; voice line per clip; pull-in transitions + swoosh; gold/silver/bronze numbers; red arrow on the hook; rage-bait labels.
- 2026-12-07: strip music baked into clips, add more SFX (Rank05 v2).
- 2026-12-07: your own clips go first, then my scouted ones (Rank05).
- 2026-12-06: "I got this" capped at once per Short (you said it was overused).
- 2026-12-11: from [[Top 5 Viral Shorts 2026-12]]: cap 45 s with #1 longest, fewer SFX, keep the source's on-screen text. Music bed declined.
- 2026-12-02: added 6b (reference channel research).
- 2026-12-02: page created from Rank01 rounds 1–3 and FOLLOW THIS.

> Master list of everything you said in all chats: [[Your Instructions (All Chats)]]
