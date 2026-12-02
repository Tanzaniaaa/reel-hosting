# REEL FACTORY PLAYBOOK
The complete procedure for making one reel for the page. Every automated run follows this file.
Quality bar: the reel must be as good as `examples/smiling_house` and `examples/humming_town` (the best reels so far).

## 0. Setup (each run starts in a fresh cloud session, no PC needed)
1. `add_repo` Tanzaniaaa/reel-hosting with push access, then `git clone --depth 1 https://github.com/Tanzaniaaa/reel-hosting ~/reel-hosting`.
   The factory is `~/reel-hosting/factory`. Export `FACTORY=~/reel-hosting/factory`.
2. `bash $FACTORY/tools/setup_env.sh` installs Blender (bpy), Kokoro TTS + model, and the audio libraries.
3. Work in `~/work/<slug>/` (NOT inside the repo; only the final mp4 and the text files go into the repo).

## 1. Pick the story (2 min)
- Read `story_log.json`. Never repeat a premise, location or twist used in the last 30 entries.
- Read `ideas_bank.md`. Take the first unused idea that fits today's rotation, or invent a better one in the same spirit.
- Rotation by slot: 08:00 strange-rule town · 13:00 creepy home · 18:00 impossible job / place · 21:00 the darkest or most twisted idea of the day.
- When `insights.md` exists, lean toward the formats it says performed best.

## 2. Write the script (the viral formula, followed strictly)
- The first line always starts "In this town…" / "In my house…" / "In this school…" / "In this hotel…" etc., and states the strange rule or behaviour in under 12 words.
- Line 2: "I'm the only one who …" (the hero is the exception).
- 0:00–0:20: 3 funny or creepy examples of the rule, each with its own shot, plus **THE LAW** in big red words ("Never. Stop. X.").
- By 0:20: **plant the mystery**, something that doesn't fit (it hums back at night, the mirrors show something else, the door upstairs…).
- 0:20–0:50: escalate every 10–15 s with a new strange detail. Add a moment of near-silence when it fits (silence makes viewers look up).
- 0:50–1:20: the hero investigates, then **the reveal** that explains the rule (it must be surprising but make sense).
- Last 10 s: **the second twist**. It turns the ending upside down in 1–2 lines, then THE END. No "Part 2".
- 18–26 lines, total voice 55–75 s, total reel 75–110 s (never over 2:00).
- Plain words, short sentences, a pause in "..." before every reveal word.
- Voices: narrator **am_puck 1.1** (THE page voice, never change it). Others: am_onyx 0.85 (old or deep man), af_sarah 0.9 (warm woman), af_bella 0.95 (creepy-sweet woman), bf_emma 0.88 (grandma). No emotion effects on voices.
- Safety: spooky, never gory. No real people, brands or copyrighted characters. Kid-friendly creepy (like Goosebumps).

Files: `lines.txt` (id|voice|speed|text), `shots.json` (list of [shot_name, [line ids], pre_s, post_s]).
Then run: `python3 $FACTORY/tools/tts.py lines.txt vo && python3 $FACTORY/tools/timeline.py shots.json`.

## 3. Build the scene (`scene.py`)
- Start the file with `exec(open(os.path.join(os.environ['FACTORY'],'lib','core.py')).read())`.
  core gives: mat/box/cyl/sphere/text/empty, K (keyframe), Hero (blocky character: .head .eyes .mouth .arms .legs .walk() .shock() .smile()),
  npc(), carriage(), face_kit(h,'smile'|'frown'|'flat', tears, wide), set_face, wink, member() pattern (see examples/smiling_house/scene.py),
  cam/camkey/campath/camshake, vis_tree(root,a,b), localize/darken (per-room lights out), sh(name)->(a,b) frames, vf(line,frac)->frame,
  CAM_SWITCH list, life_pass(punches=[(cam,frame)]), finish(world_col, exposure).
- **Reuse the sets in the examples**: town and street (humming_town), house rooms, mirror world and mask room (smiling_house), train carriages and engine (train series).
- Hero (orange hoodie, green beanie) is the page's mascot and must be the main character in every reel.
- Every shot gets its own camera, appended to CAM_SWITCH at the shot start. Vary shot types: wide establishing → close-up → over-the-shoulder → insert → high aerial for reveals.
- Faces must be visible in close-ups. A character faces -Y when face=0, so a camera in front of them sits at -Y.
- Use `vis_tree` for every character that is only in some shots. **Call it after parenting any extra props to them**, or the props stay visible.
- End with `life_pass(punches=[...reveal cams...])` then `finish(world_col, exposure=0.75)`.

## 4. QUALITY GATE (mandatory, this is what makes it look professional)
1. Render test stills of every shot: `TIMELINE=timeline.json python3 scene.py -- 0.4 $PWD/tst/a_ 0 <NF> f1,f2,...` (one frame in the middle of each shot).
2. Tile them (ffmpeg hstack) and **look at them**. For every shot check: subject visible and framed, no camera inside walls or props, no object blocking the face, the rule sign readable, faces have the right expression.
3. Fix problems (move cameras, characters or props) and re-render until every shot passes. At most 4 rounds.

## 5. Render, sound, captions, assemble
- `bash $FACTORY/tools/render.sh scene.py` (about 35–50 min; two halves in parallel; run it in the background and poll).
- `audio.py` uses `lib/audio.py` (Reel class). Mandatory layers: `mystery_bed()` (the page's signature sound), `ticks()`, `cut_whooshes()`, a `riser()` before every reveal, `hit()` + `sting()` on reveals, scene SFX (footsteps, creaks, slams, whispers…), a recurring melodic motif (`music_box` or a hummed or whistled tune) that becomes warped near the twist, near-silence before the final twist, then `end_hit()`. Save to `mix.wav`.
- `captions.py`: `make_captions(highlight={...key words...}, merges=[(('five','hundred'),'500')], line_styles={'<law line id>':'rule','<other voice id>':'voice2'}, teaser='WAIT FOR THE ...', end_text='THE END', night=[(shot_a, shot_b)])`.
  The teaser is a promise about the ending ("WAIT FOR THE MIRROR...", "DON'T SKIP THE ENDING..."), shown for the first 6 s.
- `bash $FACTORY/tools/assemble.sh <slug>.mp4`, then `bash $FACTORY/tools/contact_sheet.sh <slug>.mp4 sheet.jpg` and **look at the sheet** as the final check.

## 6. Caption, deliver, post
- `post.txt`: hook line (≤125 chars, includes "wait for/watch till the …"), a question that invites comments, 6–9 hashtags (#animation #storytime #plottwist #creepy #mystery #animatedstory #blocky #shorts #fyp + 1–2 topic tags). Also a pinned-comment idea and a cover-frame idea.
- Upload the mp4 to the public GitHub repo `reel-hosting` (path `reels/<date>_<slug>.mp4`) and use its raw URL.
- Buffer: organization "My organization", channel = the Instagram channel (list_channels). `create_post` with `saveToDraft: true`,
  schedulingType automatic, metadata.instagram {type:'reel', shouldShareToFeed:true, isAiGenerated:true, firstComment:<pinned comment idea>},
  assets [{video:{url:<raw url>}}], text = post.txt caption. **Never publish without approval: always a draft.** The user approves in Buffer ("Add to Queue").
- Append to `factory/story_log.json`: {date, slot, slug, premise, location, rule, twist, duration_s, file} (it is pushed with the reel).
- Send a short notification to the user: the title, the hook and "draft ready in Buffer".

## 7. Weekly learning (Sunday 21:00 run only)
- `get_aggregated_post_metrics` + `list_posts(includeMetrics)` for the last 7 days. Rank reels by views, average watch time, shares and comments.
- Write `factory/insights.md` (commit and push it): which openers, rules, twists, lengths and slots won, and what to do more and less of next week. Update `ideas_bank.md` with 30 fresh ideas in the winning styles.

## Never
- Never reuse another creator's audio, voice or characters. Never post without the user's approval. Never skip the quality gate.
