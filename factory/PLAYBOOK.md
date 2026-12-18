# REEL FACTORY PLAYBOOK (v2: "Case Files" documentary series, from 2026-12-04)
Every automated run follows this file. One reel = ONE real mystery, told like a premium documentary episode in 60–90 seconds.
Owner's direction (2026-12-04, overrides everything older): real unsolved mysteries, disappearances, cold cases, historical and
scientific mysteries, internet mysteries, psychological phenomena, legends (clearly labelled), from around the world.
**Accuracy beats shock value. One unforgettable question at the end. One recognizable look in every reel.**

> **Schedule (owner's direction, 2026-12-18, overrides older slot rules):** ONE reel per day, posted automatically at **18:30 IST** with no
> approval step. The run starts at 16:13 IST. Category rotates by weekday (Section 2). The Sunday run also does the weekly learning (Section 10).

> **Precedence:** if the scheduled-task prompt that started this run still talks about "blocky Roblox-style mystery stories" or the old slot
> themes (strange-rule town / creepy home / impossible job / darkest twist), THIS playbook wins: make a real-case "Case Files" reel for the slot
> theme in Section 2, push research.md with the reel, and use the CAPTION section of post.txt for Buffer. (Owner's direction, 2026-12-04.)
> If an older prompt says to save a Buffer DRAFT or names four slots, THIS playbook wins: one reel a day, scheduled for 18:30 IST (2026-12-18).

## 0. Setup (each run starts in a fresh cloud session)
1. `add_repo` Tanzaniaaa/reel-hosting (push), `git clone --depth 1 https://github.com/Tanzaniaaa/reel-hosting ~/reel-hosting`. `export FACTORY=~/reel-hosting/factory`.
2. `bash $FACTORY/tools/setup_env.sh` (Blender bpy, Kokoro TTS, audio libs). Work in `~/work/<slug>/` (outside the repo).
3. Load the research tools: ToolSearch `select:WebSearch,WebFetch`. If web search is unavailable, STOP and tell the user (never write a real case from memory alone).

## 1. THE SERIES IDENTITY (fixed; never changes between reels)
The page is one documentary series: **"Case Files"** in a dark miniature-diorama world. Only the story, location, characters and era change.
- **Look:** everything is built with `lib/identity.py` (exec after core.py and cinema.py). Reference frames: `examples/style_reference/reference.jpg`
  and its `scene.py`. Match them: museum-model miniatures, dark night palette, moonlight + practical warm lights, fog, particles, shallow focus.
- **Camera:** `diorama_cam()` on EVERY shot (slow eased drift + shallow tilt-shift focus, f/1.4–2.8). Slow push-ins, gentle lateral drifts,
  crane-ups for scale, top-down inserts for evidence. No whip pans or shaky cams except one `camshake` on the biggest reveal.
- **People:** `person()` only: muted period clothing, calm small eyes, a nose, a thin mouth; emotion comes from brows (`mood`, `set_brows`),
  head and body language. Never cartoon grins or frowns, never sensational poses. Real people are generic respectful figures (right era,
  clothing, number of people), never claimed likenesses. No bodies, injuries, blood or weapons in use: imply with places and objects
  (an empty tent, footprints, a stopped clock, a chair pushed back).
- **The mascot** (orange hoodie, green beanie) is THE INVESTIGATOR: `investigator()` in `case_room()` only. He appears in exactly two
  beats: the THEORIES beat (at the evidence board, pinning cards with `pin()` + `red_string()`), and the FINAL QUESTION (at the desk or board,
  turning to the camera). He is never inserted into the real events.
- **Evidence inserts** in every reel (at least 2): `case_doc()` (typed report lines), `photo_print()`, `map_card()` with the real place name.
- **Grade + text:** `make_captions(case=(no, title, subtitle), labels=[...], places=[...], end_stamp=..., look='case')`. Case card at the start,
  calm 1–3 word captions, typewriter place/date stamps, FACT/THEORY chips, red stamp at the end ("UNSOLVED", "CASE OPEN", "NEVER EXPLAINED").
- **Sound:** background music = `music_track()` ONLY (the owner's track "Apprehensive at Best", Biz Baz Studio, `assets/music/apprehensive_at_best.mp3`, chosen 2026-12-05;
  never `mystery_bed()`, `doc_theme()` or any other music) + `typewriter()` on the case card and every place stamp,
  `paper()` on inserts, `pin()` on board cards, `stamp()` on the end stamp, location ambience (`wind`, rain, sea, footsteps), a `riser()` +
  soft `hit()` before key reveals, near-silence before the final question, `end_hit()`. No cheesy stings; restraint = documentary.
- **Narrator:** `bm_lewis` speed **1.05**, plain (no +bold), every reel (the series voice: deep, dark British male, chosen by the owner 2026-12-04 evening,
  replacing am_eric+bold). bm_lewis reads slowly: keep scripts to ~110–140 words so the voice stays at 38–52 s (reel 45–60 s, retention v3). Quotes from documents or witnesses: `bm_george 0.9` (men) or
  `bf_emma 0.9` (women), always introduced ("The search report reads...", "One witness said...").
- **Case number:** 1 + the highest `case_no` in story_log.json (first documentary reel = 1). Shown as CASE FILE #001.

## 1b. STATS REVIEW (mandatory, every run, BEFORE picking the case: the owner wants every reel analysed and the next reel fixed)
1. Buffer `list_posts` (org 6b1093d12f50aa0f8cc6bfa4, channel 6b1096578541f09ecb243f2e, status sent, includeMetrics true, first 100,
   `_save_result_to_file: true`). Metrics lag ~24 h, so yesterday's reel may still read 0: say so and use the newest reel that has data.
2. Update `factory/reel_stats.json` (one entry per reel: sent_utc, slug, duration_s, views, reach, avg_watch_s, completion_pct = avg/duration,
   likes, saves, shares, comments, format, kind reel|carousel, fan_score = (saves + shares + comments) per 100 reach) and for each reel with data compute **drop_line**: the script line playing at second avg_watch_s,
   from `reels/<date>_<slug>_script/timeline.json` + lines.txt (older reels have no script folder: say "unknown").
3. Diagnose the newest reel(s) with data (compare with the Case Files median in reel_stats.json):
   - views < 30 → Instagram stopped testing it: the first 1–2 s failed (first frame, hook words, headline). Fix the opening.
   - avg watch < 10 s → same: opening failed.
   - completion < 35 % → people left at drop_line: name that line and the beat it belongs to (set-up, biography, theories...) and cut or
     move that kind of beat in today's script.
   - likes/views < 1.5 % or 0 comments → strengthen the on-screen `ask=` question and the caption question.
   - fan_score is the GENUINE-AUDIENCE signal the owner cares about: rank topics/hooks by it, not by views alone.
   - a winner (views ≥ 2× median or completion ≥ 50 % or fan_score ≥ 2× median) → copy its hook pattern, first frame and category.
4. Write the result at the top of `insights.md` under "LAST REELS DIAGNOSIS (date)": a table of the last 7 reels + 1–3 fixes, and write in
   research.md "Fix applied from stats review: ...". Today's reel MUST apply those fixes. Never fake numbers: if Buffer returns no metrics, say so.

## 2. Pick the case (research-first)
- **Daily rotation (one reel a day, by IST weekday):** Mon historical/ancient · Tue disappearances · Wed internet/broadcast/scientific/hidden places ·
  Thu darkest (cold cases, unexplained deaths, legends) · Fri historical/ancient · Sat disappearances · Sun internet/scientific/psychological.
  The ideas_bank sections keep their old slot headings; they map to these categories:
- Old slot headings (India time): **08:00** historical mysteries, ancient secrets, lost civilizations, mysterious discoveries · **13:00** disappearances
  (people, ships, flights, villages, expeditions) · **18:30** internet / broadcast / scientific / psychological / government mysteries, hidden places ·
  **21:30** the darkest: cold cases, unexplained deaths (respectfully), real events behind legends, paranormal claims (labelled as claims).
- Take the first suitable unused case for the slot in `ideas_bank.md` (or a better one), never a case in story_log.json. Mix countries and continents;
  don't repeat a country two reels in a row. Lean on `insights.md` when it exists.
- **Suitability rules:** the story can be told completely and accurately in 60–90 s; there are good public sources; it does not require accusing an
  identifiable living person; avoid cases where a private victim died in the last ~15 years unless extremely widely covered, and even then keep it
  about the mystery, not the victim's suffering. No real names of uncharged suspects. Children as victims: skip.
- **Status check (mandatory):** search whether the case has been solved, re-opened or re-explained recently (e.g. the Somerton Man was identified
  in 2022; the Phantom of Heilbronn was contaminated swabs). If solved, either skip it or tell it honestly as "solved" with that ending.

## 3. Research (15 min, write `research.md`)
- At least 3 independent reputable sources (official reports, court/police statements, major newspapers, encyclopedias, academic work,
  established museums). Fetch them; don't rely on snippets. Never use a single blog/YouTube/creepypasta site as a source for a fact.
- `research.md` sections: Summary · Timeline (dates, places, numbers) · **Facts table** (claim | label | source URL) with labels
  CONFIRMED / OFFICIAL FINDING / WITNESS CLAIM / THEORY (+ who proposes it) / LEGEND / UNVERIFIED / DISPUTED · Theories (2–4, with the
  strongest evidence for and against each) · Current status · Sensitivity notes (families, names, things not to show) · Sources list.
- Pick the ONE unforgettable question the reel will end on (true, specific, still open).

## 4. Script (`lines.txt`, RETENTION formula v3, 2026-12-18: every line must add value)
Why (reel_stats.json, 36 Case Files reels): median 87 views; 15 reels died under 30 views with ~16 s average watch (swiped in the opening);
the ones that reached 100+ held ~30 s, i.e. viewers leave 20-30 s in, during the background/biography set-up. Best ever: Phaistos Disc, 73 %
completion (one object on screen from frame 1, one mystery, no biography). So: SHORTER, object-first, no set-up block, a re-hook mid-reel.
1. **Hook (0–2 s):** the strangest verified detail WITH a number, said in the first 2 seconds, spoken under 9 words if possible; the object/place on
   screen and the big `hook=` headline (3–6 words) from frame 1. Never open on a name, a date alone, a landscape, the sea or the night sky.
2. **Context (one line, max 4 s):** who/where/when compressed into a single line. NO biography (birthplaces, careers, how they got famous).
3. **Escalation (2–4 lines):** each line a new, stranger verified detail; attribution words built in ("Records show...").
4. **Re-hook at 15–22 s (mandatory):** one short line that opens a loop: "But the strangest detail is the last one." / "And then investigators
   found something else." (only if true: the loop must be paid off later).
5. **The impossible part (1–2 lines):** pay off the loop. Witness claims introduced as claims.
6. **Theories (case room, max 2 theories, ONE line each, ~8 s total):** "Theory one: ... Theory two: ...". Problems with each go in the pinned comment.
7. **Ending (last ~6 s):** the one question in the voice, the `ask=` one-word two-option question on screen (e.g. "STORM or STEAMER?"), silence,
   the stamp. The last shot should echo the first frame (same object/angle) so the reel loops cleanly.
- **10–14 lines, ~110–140 words, voice 38–52 s, reel 45–60 s.** Plain, calm sentences. "..." before reveal words. No hype adjectives.
  Numbers and dates exact as in research.md.
- Format: `id|voice|speed|text`; `shots.json` as before. Then `python3 $FACTORY/tools/tts.py lines.txt vo && python3 $FACTORY/tools/timeline.py shots.json`.

## 5. FACT-CHECK GATE (mandatory, before building the scene)
Spawn ONE independent agent (Agent tool, general-purpose) with only: lines.txt, research.md, and this instruction: "Verify every factual claim in
lines.txt with your own web searches (WebSearch/WebFetch). For each line: OK / WRONG / UNSUPPORTED / NEEDS LABEL (speculation or claim stated
as fact) / SENSITIVE (accusation, victim treatment). Give corrections with sources." Fix every flagged line and re-run TTS. If a core fact cannot be
verified, change the case. Save the agent's report into research.md.

## 6. Build the scene (`scene.py`)
- Header: exec `lib/core.py`, `lib/cinema.py`, `lib/identity.py` (in that order). Use the style_reference scene as the template.
- Sets: the real location(s) as miniature dioramas (ground/hills/forest/rocks/sea/buildings + custom props of the real place and era),
  the `case_room()` (for theories + ending), and the evidence inserts. Every frame has foreground, midground, background detail,
  `particles()` (snow, rain, dust, ash), `fog_cards()` behind subjects, `low_fog()` outdoors, practical lights with `beam()` / `glow_window()`.
- Shot plan: first frame = the mystery itself (the place / the object / the empty scene) with the case card over it. Vary: wide establishing
  aerial → medium → close-up on a face (brows!) → top-down insert → aerial reveal. New shot on every beat (every 3–6 s).
- `vis_tree` characters per shot (after parenting props). `life_pass(punches=[...])` (punches only on 1–2 reveals), then `id_finish()`.

## 7. QUALITY GATE (mandatory)
1. Test stills of every shot: `TIMELINE=timeline.json python3 scene.py -- 0.4 $PWD/tst/a_ 0 <NF> f1,f2,...` (one per shot; two for long shots).
2. Grade them with `cinema_grade('case')`, tile, and LOOK. Each shot: subject framed and in focus, faces visible in close-ups, nothing blocking
   faces, no camera inside walls, text on documents/cards readable, no empty or flat frame, no fog over faces, first frame shows the mystery,
   **it matches reference.jpg** (same palette, same figures, same feel), nothing gory or disrespectful, period details right (clothes, vehicles).
3. Fix and re-render until all pass (max 4 rounds). Camera tip: `camkey` in core keeps Euler angles continuous; if a shot still looks upside down,
   check the keys.

## 8. Render, sound, captions, assemble
- `bash $FACTORY/tools/render.sh scene.py` in the background (`nohup ... &`), poll with sleeps; never end the turn while it runs.
- `audio.py` with `lib/audio.py` (Section 1 sound rules: `A.music_track()` is the only background music). Save `mix.wav`.
- `captions.py`: `make_captions(case=('001','DYATLOV PASS','URAL MOUNTAINS, USSR · FEB 1959'), labels=[('4','8','CONFIRMED'),('15','15','WITNESS CLAIM'),
  ('17','19','THEORY')], places=[('slope','KHOLAT SYAKHL · 1 FEB 1959')], highlight={...}, merges=[...], line_styles={'<quote id>':'voice2'},
  hook='46,000 MILES ALONE.\\NTHEN GONE.', ask='STORM or STEAMER?', end_stamp='UNSOLVED')` (`hook` and `ask` mandatory; no teaser). Every line that is not plain confirmed fact is inside a labels range.
- `bash $FACTORY/tools/assemble.sh <slug>.mp4`. **Then compress for hosting:** `ffmpeg -i <slug>.mp4 -c:v libx264 -preset veryfast -crf 24
  -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p -c:a copy -movflags +faststart final.mp4` (the grain makes the raw file ~500 MB; GitHub max 100 MB).
- `bash $FACTORY/tools/contact_sheet.sh final.mp4 sheet.jpg` and LOOK at it (final check: identity, captions, chips, stamp).

## 9. Caption, deliver
- `post.txt`: CAPTION = factual hook line (≤125 chars) + "Watch till the end: ..." only if true + one discussion question + a short honesty line
  ("Based on public records. Theories are labelled as theories.") + 7–9 hashtags (#unsolvedmysteries #mystery #unsolved #documentary #history
  #animation #casefiles + 1–2 topic tags such as #truecrime #coldcase #ancienthistory #internetmystery). Then PINNED COMMENT IDEA (the open question
  + one detail that didn't fit), COVER FRAME IDEA, and SOURCES (the URLs).
- **Growth lines in every CAPTION (2026-12-18):** end the caption with "Sources in the pinned comment. Corrections welcome." and
  "Follow for a new real case every day." The PINNED COMMENT IDEA must contain the one-word question, one extra detail AND 2–3 short source names
  (e.g. "Sources: Dictionary of Canadian Biography, Wikipedia (Spray), WoodenBoat"). Accuracy is the page's selling point: show it.
- **CAROUSEL (every run, after the reel):** write `slides.json` (6–8 slides: 1 = hook + number over the strongest frame; then the verified facts
  with chip CONFIRMED, a timeline slide, theories with chip THEORY, last = the open question with chip OPEN QUESTION + "Tell us: A or B?" +
  "Sources in the caption"); backgrounds = rendered frames (`frames/f_XXXX.jpg`, pick clear ones: object, face, evidence insert). Only facts from
  research.md, max ~30 words per slide, no arrow glyphs. `python3 $FACTORY/tools/carousel.py slides.json carousel`, tile the slides and LOOK
  (text readable, nothing covering faces). Push `reels/<date>_<slug>_carousel/slide_NN.jpg`, then Buffer `create_post` (same channel;
  do NOT use upload_asset: it is refused on this connection; image URLs work like the reel's video URL) with `metadata.instagram {type:'post', shouldShareToFeed:true, isAiGenerated:true}`, assets
  `[{image:{url:<raw slide url>, metadata:{altText:'<slide text>'}}}...]`, `mode:'customScheduled'`, `dueAt: <TOMORROW>T12:30:00+05:30`, text = carousel caption
  (hook line + 2-line summary + the one-word question + "Sources:" with the URLs + "Follow for a new real case every day." + the reel's hashtags).
  A carousel failure must never block the reel: if it fails, say so in the notification.
- Push to the repo: `reels/<date>_<slug>.mp4` (the compressed final.mp4), `reels/<date>_<slug>_post.txt`, `reels/<date>_<slug>_research.md`,
  `reels/<date>_<slug>_script/` (lines.txt, shots.json, timeline.json: the stats review needs them to find the line where viewers left), `factory/reel_stats.json`,
  updated `factory/story_log.json` and `factory/ideas_bank.md`. Check the raw.githubusercontent.com URL returns 200 and the right size.
- Buffer: org 6b1093d12f50aa0f8cc6bfa4, Instagram channel 6b1096578541f09ecb243f2e. `create_post` with `mode: "customScheduled"`, `dueAt: "<today>T18:30:00+05:30"` (if that time has already passed, `mode: "shareNow"`), schedulingType automatic,
  metadata.instagram {type:'reel', shouldShareToFeed:true, isAiGenerated:true}, assets [{video:{url:<raw url>}}], text = the CAPTION.
  **No approval step (owner, 2026-12-18): schedule it directly.** Never save it as a draft. Every gate (fact-check, quality, contact sheet) must pass first;
  if any gate fails or a core fact can't be verified, DON'T post: save a draft instead and say why in the notification.
- story_log.json entry: {date, slot, slug, case_no, title, country, category, status ("unsolved"/"solved"/"disputed"), hook, final_question,
  theories, sources, duration_s, file}. Mark the idea USED in ideas_bank.md.
- Notify the user (PushNotification in scheduled runs): title, case number, hook, length, pinned-comment idea, "Scheduled for 18:30 IST" (or what failed).

## 10. Weekly learning (Sunday run only, after the reel)
- `get_aggregated_post_metrics` + `list_posts` (with metrics) for the last 7 days. Rank by views, average watch time, shares, saves, comments.
- Write `factory/insights.md`: which categories, countries, hooks, lengths, slots and ending questions won; what to do more/less. Refill
  `ideas_bank.md` to 40+ unused cases in the winning styles (each with a one-line status note). Commit and push.

## Never
- Never present speculation, legends or witness claims as fact. Never accuse identifiable people. Never show gore or victims' bodies.
- Never change the series look, narrator, theme or text style. Never put the investigator inside real events.
- Never reuse another creator's footage, audio or characters; never draw real people's likeness from photos. Never post a reel that failed a gate.
- The old fictional examples (smiling_house, humming_town, train_finale) are for set-building technique only, not for story or tone.
