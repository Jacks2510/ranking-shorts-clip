---
tags: [ranking-shorts, scouting, algorithm]
version: 0.2
updated: 2026-12-02
---
# Scouting Algorithm (v0.2)
Back to [[Ranking Log]] · [[FOLLOW THIS TO CREATE THESE CLIPS]] · [[Sound Effects Library]]

This is how I find and score clips for Ranking Shorts. **It learns from your feedback:** every approve, reject or edit you give gets added under "Learned from you", and the weights change.

## Step 0: Topic and sources (your rules, 2026-12-11; see [[Ranking Rules]] section 0)
- ⭐ **Copy competitor outliers:** take the topic from a competitor Short at 3x or more its channel's median views, recent first.
- Find **organic originals** for it: mostly TikTok (a lot more than YouTube, user rule 2026-12-12), then the niche subreddits, then YouTube as a smaller extra source. Reverse image search the outlier's clips. No compilations or narrated channels; vertical and close; the moment happens on camera.

## Step 1: Break the source into candidate moments (automatic)
1. Download the source and run ffmpeg scene detection (`gt(scene,0.3)`). For a compilation, each scene is one candidate. Never cross a cut.
2. Run a whisper transcript and tag `(laughing)`, `(screaming)`, `oh my god`, `no!` and so on. Weigh this against the [[Removed Clips Analysis]] lesson: loud is a *candidate signal* only, not proof the moment is funny.
3. Build a timestamped contact sheet of the whole source (a frame every 2 s, cropped to the vertical phone frame). Then make a 10-frame row per candidate scene so every segment gets looked at.
4. Use yt-dlp -j heatmap most-replayed peaks to locate candidates in compilations. ffmpeg drawtext on Windows needs fontfile=C\:/Windows/Fonts/arial.ttf, and label time as t+offset (t is already real seconds after fps filter).

## Step 2: Hard filters (drop on sight)
- No clear **physical payoff** inside the scene: no fall, crash, collapse or hit.
- The payoff is **too small, far away or blurry** to read on a phone in 9:16.
- More than about 3 s of setup before anything happens, if it can't be trimmed.
- Talking-heavy with no visual payoff (locker girl).
- Ceremonies or performances with no fail.
- **Old, low-res or choppy/laggy footage:** check upload year and resolution with yt-dlp (`upload_date`, `height`) and prefer 2020+ and 720p+ sources.

## Step 3: Score (your table, harsh)
| Criterion | Max | What earns points |
|---|---|---|
| Funny | 25 | Irony or subversion (overconfidence → fail; an authority figure fails; a huge build → collapse); the payoff is bigger than expected |
| Viral potential | 25 | Instantly readable with no context; "wait, what" factor; relatable setting (school or teacher = high) |
| Hook strength | 20 | **The first 1 s** already shows motion toward danger or something absurd. A hook score of 15+ means it can open |
| Emotional reaction | 15 | Audible crowd reaction or scream; the victim's reaction; the viewer flinches |
| Context | 5 | Needs zero setup to understand |
| Replay | 10 | Fast, so you want to see the frame again; something like a foot going through the floor |

**Score bands:** 80+ is a top or opening clip. 70–79 is a strong mid. 60–69 is filler, usable early in the countdown. Under 60, use only if you ask for it.

## Step 4: Ordering
- Sort by total score: the lowest gets the highest number, and #1 is the best.
- **Hook override:** if any clip has a hook score of 15+ *and* a total of 80+, it plays first. Otherwise play bottom-to-top and end on #1.
- Your must-include clips get placed first, then the rest are scored around them.

## Step 5: Sound plan (see [[Sound Effects Library]])
- For each clip: a **wind-up** (slide whistle, "I got this", "hold up wait a minute"), then an **impact on the contact frame** (pipe, vine boom, bonk, slip), then a **reaction** (Tom scream, Yoda groan, wheeze).
- The top two clips get a song stinger (Skyfall, John Cena, sad violin).
- No music bed (Monkeys Spinning Monkeys is banned). Original audio always stays in.

## Learned from you (feeds the weights)
| Date | Your signal | Rule it became |
|---|---|---|
| 2026-12-01 | Removed 11 clip-channel posts as "not entertaining" | Loud ≠ funny. A clip needs a one-sentence joke or surprise |
| 2026-12-01 | Too long, not too short | Trim to the entertaining part only |
| 2026-12-02 | Wad clip: "cut too early before the big reaction" | Never cut before the payoff or reaction ends |
| 2026-12-02 | Wad clip: "intro too long" | Open as close to the setup as possible |
| 2026-12-02 | Picked "hole in the floor" as the Rank01 opener | You value **absurd property-destruction fails** and **instant visual hooks**: something visibly breaking in the first 2 s. Boost Hook and Replay for these |
| 2026-12-02 | Rank01 round 1: cut the **hurdle faceplant** and **chicken-fight suplex**; picked the **Pepsi-bottle jump** and the **desk-climb collapse** instead | See "Pattern analysis: Rank01 round 1" below |
| 2026-12-02 | Picked the hallway sprinklers | You like **chaos in a school setting**: mass panic, everyone reacting. Boost Emotional reaction for group chaos |
| 2026-12-11 | Waterslide scout: kept launches/absurd (belly launch, wall ride, ramp launch, dog, slide bowling); cut far-away multi-lane wipeouts, blurry inflatable fall, plain bottom-of-slide collision | Launches and absurd outcomes beat ordinary collisions; drop payoffs that are far away or blurry. YouTube heatmap peaks found 3 of 5 approved picks: use them first on compilations. |
| 2026-12-11 | Rejected kiddie-pool launch as crazy old and laggy | Hard filter: no old, low-res or choppy/laggy footage. Check upload year and resolution with yt-dlp (`upload_date`, `height`) and prefer 2020+ and 720p+ sources. |
| 2026-12-11 | Rejected lake inflatable launch from a reaction compilation | Avoid reaction-video sources and far-away launches; the payoff must be close and readable. |
| 2026-12-11 | Rejected inflatable drop with face reaction only | A waterslide clip needs an actual wipeout or launch; a reaction alone is not funny. |
| 2026-12-11 | User asked for an AI broken-waterslide free-fall clip as the hook | AI (Sora/Veo) absurd clips work as hooks. YouTube search barely finds them; use WebSearch restricted to tiktok.com, then yt-dlp the TikTok URL (some posts are IP-blocked). Never open TikTok in the browser pane (autoplay sound). |
| 2026-12-11 | Moved the dog clip to #2 | Animal moments rank high with the user; score them up for Funny and Viral. |
| 2026-12-11 | Rejected all Rank11 car-fail clips ("really not happy") and sent 2 sourcing tutorials | Clips came from one narrated YouTube compilation: horizontal CCTV shown small, aftermath-only shots. Source **organic originals** (TikTok, then Reddit niche subs, then YouTube): vertical, close, the moment happens on camera, no commentary, music or counters. See [[Sourcing Tutorials Notes 2026-12]]. |

## Sound rules from you
- **The vine boom goes on almost every clip,** on the impact frame (2026-12-02). Use the pack in [[Sound Effects Library]] first.
- **Never use emotional damage** (2026-12-02).
- **⛔ No Monkeys Spinning Monkeys music, ever** (2026-12-02). For now there's no background music bed.

## Visual rules from you
- **The ranking list is small:** numbers about 70 px, labels about 40 px at 1080 wide, in the top half of the frame. Match the [[Content and UI References]] screenshots (2026-12-02).

## Pattern analysis: Rank01 round 1 (2026-12-02)
**What you kept or picked:** hole in the floor, sprinklers, Pepsi-bottle jump, desk-climb collapse, teacher hoverboard, book tower.
**What you cut:** hurdle faceplant (track meet), chicken-fight suplex (horseplay).

The patterns:
1. **Something dumb gets attempted *indoors at school*, and school stuff breaks or betrays them.** That covers the floor tile, the sprinklers, the desks splitting, the teacher's book tower and the teacher's hoverboard in the hallway. Both cuts happened outdoors or in sports (a track hurdle, a chicken fight), which is *normal* in context. A hurdle fall is expected at a track meet; a hole in the classroom floor isn't.
   → **New rule: score "out-of-place absurdity" highly.** The question is whether the setting makes the fail unexpected. A school or classroom setting with a stunt that shouldn't happen there scores high. A sport fail in that sport's own setting scores low.
2. **A self-inflicted dumb idea beats an accident.** The bottle jump, the desk crawl, the book tower and riding a hoverboard indoors are all a stupid plan that you can see coming. The irony is the build-up. Horseplay between two people (the chicken fight) reads as random roughhousing.
   → **Boost Funny for a "visible dumb plan, then the obvious consequence".**
3. **Objects failing beat body impacts.** The floor tile breaks, the desks split, the books topple, the board shoots out. The hurdle and the chicken fight are only bodies hitting the ground.
   → **Add +3 Funny / +3 Viral when an object or the building is the punchline.**
4. **Teachers and authority figures failing are gold** (two of six kept).
5. **My "Hook" scores were too generous for clean sports clips.** The hurdle got 15 because it's fast, but it's generic.
   → **Hook strength now also asks: is it *unusual* in the first second,** not just whether there's motion?

**Weight changes (v0.2):**
- Funny: "out-of-place" + "dumb plan" + "object fails" each add +2–3.
- Viral: school or teacher setting +2; generic sport fail −3.
- Hook: generic athletic motion caps at 12/20.

## Next version (v0.2 plan)
- A script `scripts/rank_scout.py` that does Step 1 automatically and outputs a ranked candidate list: scene cuts, audio spikes, motion spikes (frame-difference peaks), transcript tags, and per-scene contact rows.
- After your approve or reject on Rank01, adjust the weights in this note.

## Topic outliers scan 2026-12-12 (last 30 Shorts per channel, yt-dlp, views / channel median)
- tinyranks "Cutest Baby Responses" series: 102x (20.8M, 11-05) plus 8 more editions at 10-48x; zappyranker copied it (17x).
- zappyranker "Cutest Baby Falling in Love" 51x (18.6M); "Dad Carrying Baby" 10x; "Boy toddler vs girl toddler" 30x.
- sunsolotl: Physics Moments 16x (173M, 09-14), Twisted Moments 9x (98.5M, 10-31), Rock Paper Scissors POV 9x (95.7M), Brain Not Braining 8x (83.4M).
- mrpurifiedwater: Underwater Moments 7x (61M, 11-21), This Is The End 6x (49.5M), Gender Reveals 5x (41.7M).
- Proposed to the user: Baby Responses, Twisted, Brain Not Braining, Underwater, Gender Reveal Fails.
