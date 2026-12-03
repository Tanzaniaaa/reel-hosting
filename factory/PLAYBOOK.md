# REEL FACTORY PLAYBOOK
The complete procedure for making one reel for the page. Every automated run follows this file.
Quality bar: story pacing at least as good as `examples/smiling_house` and `examples/humming_town`, and visuals noticeably richer
(see 3b: light, haze, particles, set dressing, depth of field, post look). Retention comes first (0b).

## 0. Setup (each run starts in a fresh cloud session, no PC needed)
1. `add_repo` Tanzaniaaa/reel-hosting with push access, then `git clone --depth 1 https://github.com/Tanzaniaaa/reel-hosting ~/reel-hosting`.
   The factory is `~/reel-hosting/factory`. Export `FACTORY=~/reel-hosting/factory`.
2. `bash $FACTORY/tools/setup_env.sh` installs Blender (bpy), Kokoro TTS + model, and the audio libraries.
3. Work in `~/work/<slug>/` (NOT inside the repo; only the final mp4 and the text files go into the repo).

## 0b. THE GOAL: RETENTION BEFORE EVERYTHING (owner's direction, 2026-12-03)
Every creative choice must answer: "Will this make viewers stay for one more second?" If not, improve it.
We optimise for average watch time and completion rate, not just views. Keep the page's look, voice and pacing; make each reel
more suspenseful, more beautiful and more unforgettable than the last. The viewer should feel: "What is happening?" →
"Why did this happen?" → "I need to know the ending." → "I wasn't expecting that."

## 1. Pick the story (2 min)
- Read `story_log.json`. Never repeat a premise, location or twist used in the last 30 entries (check the twist's SHAPE too, e.g. "an old relative hands over an endless job" = the train finale).
- Read `ideas_bank.md`. Take the first unused idea that fits the slot, or invent a better one in the same spirit.
- Universes: the page is no longer only "Roblox towns". Stories can be gaming mysteries, lost levels, haunted servers, creepypasta-style
  legends, ARGs, internet mysteries, urban legends, and real unsolved mysteries retold in the blocky style, and they can mix these.
- **IP rule (hard):** never draw or name real games' characters, maps, logos or studios (no Valorant agents, Fortnite skins, GTA/Rockstar,
  Minecraft mobs, Herobrine, Slender Man, Five Nights characters...), and never present invented lore as a real company's secret.
  Instead invent our own versions that *feel* familiar: "a block-building game", "a tactical shooter with 12 agents", "an open-world
  crime game", a made-up battle-royale island, our own server names. Public-domain legends and real historical mysteries are fine
  (Roanoke, Mary Celeste, Dyatlov Pass, the Flannan Isles lighthouse, ghost ships...), retold kid-friendly with no real victims shown.
- Rotation by slot: 08:00 strange-rule world (town, school, game server) · 13:00 creepy home or building · 18:30 impossible place /
  gaming or internet mystery (lost level, deleted map, haunted server, ARG) · 21:30 the darkest twist of the day / urban legend.
- When `insights.md` exists, lean toward what it says performed best.

## 2. Write the script (the retention formula, followed strictly)
**Line 1 = THE HOOK (first 3 seconds).** Not a topic introduction: an unanswered question the viewer can only resolve by staying to the end.
  Under 12 words, concrete, slightly impossible. Patterns:
  - "Nobody knows why this town disappeared overnight..."
  - "This player found a room that should not exist..."
  - "Every kid in my school is hiding the same secret..."
  - "There's a level in this game that nobody was ever meant to find..."
  - "My house has one door... and nobody remembers building it."
  The "In my house… / In this town…" rule-opener is still allowed ONLY if it already contains the impossible detail
  ("In this town, nobody has ever seen the sun.") – never a bland setup line.
  The hook's question must be answered only near the end (the reveal), and the first frame must SHOW the mystery (not a wide establishing shot).
**Line 2:** the hero's stake ("I'm the only one who…", "And last night, I found out why.").
**Beat structure, a new mystery or turn every 5–8 seconds:**
  Hook (0–3 s) → Small reveal (3–12 s, includes THE LAW in big red words when the story has a rule) → Bigger question (12–25 s) →
  escalation beats every 5–8 s, each a NEW strange detail, never a repeat (25–50 s) → near-silence moment → Unexpected discovery /
  the reveal that explains the hook (50–75 s, surprising but logical) → Final twist in the last 8–10 s that flips the reveal →
  an ending line that keeps people thinking (a question, an object that shouldn't be there, a look into the camera), then THE END. No "Part 2".
- Each line should end on a mini-cliffhanger when possible ("…and it was still warm.", "…and the door was open.").
- Never explain too early: if a line answers a question, the same or next line must open a new one.
- 18–26 lines, total voice 55–75 s, total reel 75–100 s (shorter is better if the story holds; never over 2:00).
- Plain words, short sentences, a pause in "..." before every reveal word.
- Voices: narrator **am_puck 1.1** (THE page voice, never change it). Others: am_onyx 0.85 (old or deep man), af_sarah 0.9 (warm woman), af_bella 0.95 (creepy-sweet woman), bf_emma 0.88 (grandma). No emotion effects on voices.
- Safety: spooky, never gory. No real people. Kid-friendly creepy (like Goosebumps).
- Teaser text (first 6 s) must promise the payoff without spoiling it ("WAIT FOR THE LAST DOOR...").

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
- End with `life_pass(punches=[...reveal cams...])` then `cinema_finish(world_col, exposure)` (deeper shadows, directional key light) –
  or `finish()` for bright daytime scenes.

### 3b. CINEMATIC WORLDS (mandatory, `lib/cinema.py`, exec it right after core.py)
The renderer is Workbench (fast). EEVEE does real volumetrics but costs ~40 s/frame in the cloud (~30 h per reel), so never use it.
We fake the movie look with in-scene layers + a post look. Every location must feel like a movie set the viewer enjoys looking at:
- **Light:** `beam()` for moonlight through windows, street-lamp cones, flashlights (`outfit(h,('flashlight',))` gives the tip to aim from),
  light from a door crack. `glow_window()` and `neon()` for warm windows and signs (bloom in post makes them glow).
  At night use DARK material colours (walls ~0.1, floors ~0.08) so lights and characters pop; `cinema_finish(light_dir=...)` sets the moon/sun direction.
- **Atmosphere:** `fog_cards()` BEHIND the subject for depth haze (never between camera and face), `low_fog()` for ground mist,
  `particles()` in every shot: dust in light shafts, rain, snow, embers, fireflies, ash.
- **Set dressing, no empty spaces:** every frame has foreground, midground and background detail (debris, furniture, pictures, plants,
  cables, signs, clutter, abandoned objects). Build wide sets once, then reuse them from many angles.
- **Camera:** slow push-ins on every talking shot, dramatic reveals (pull back / crane up / whip to the thing), `dof(cam, subject, 1.4–2.8)`
  on close-ups so the background softens, low angles for menace, high aerials for scale. Vary shot length; cut on every new beat.
- **Characters:** the hero keeps the orange hoodie + green beanie (the mascot) but gets story accessories via `outfit()` (backpack, scarf,
  flashlight, headphones, glasses, cap, cape, badge). Give every other character one unmistakable silhouette item and a colour of its own.
  Faces must be expressive on every beat (shock, smile, frown, tears, wink) and visible in close-ups.
- **Post look:** pass `look='night' | 'horror' | 'warm' | 'neon' | 'day'` to `make_captions()` – it adds bloom, vignette, film grain and the colour look to grade.txt.


## 4. QUALITY GATE (mandatory, this is what makes it look professional)
1. Render test stills of every shot: `TIMELINE=timeline.json python3 scene.py -- 0.4 $PWD/tst/a_ 0 <NF> f1,f2,...` (one frame in the middle of each shot).
2. Tile them (ffmpeg hstack) and **look at them** (apply the grade to the stills too: `ffmpeg -i still.jpg -vf "$(python3 -c 'import sys;sys.path.insert(0,"$FACTORY/lib");from look import cinema_grade;print(cinema_grade("night"))')" -frames:v 1 x.png`). For every shot check: subject visible and framed, no camera inside walls or props, no object blocking the face, the rule sign readable, faces have the right expression, **no empty or flat-looking frame (add light, haze, particles or props), fog never washing out a face, the first frame shows the mystery**.
3. Fix problems (move cameras, characters or props) and re-render until every shot passes. At most 4 rounds.

## 5. Render, sound, captions, assemble
- `bash $FACTORY/tools/render.sh scene.py` (about 35–50 min; two halves in parallel; run it in the background and poll).
- `audio.py` uses `lib/audio.py` (Reel class). Mandatory layers: `mystery_bed()` (the page's signature sound), `ticks()`, `cut_whooshes()`, a `riser()` before every reveal, `hit()` + `sting()` on reveals, scene SFX (footsteps, creaks, slams, whispers…), a recurring melodic motif (`music_box` or a hummed or whistled tune) that becomes warped near the twist, near-silence before the final twist, then `end_hit()`. Save to `mix.wav`.
- `captions.py`: `make_captions(look='night', highlight={...key words...}, merges=[(('five','hundred'),'500')], line_styles={'<law line id>':'rule','<other voice id>':'voice2'}, teaser='WAIT FOR THE ...', end_text='THE END', night=[(shot_a, shot_b)])`.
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
