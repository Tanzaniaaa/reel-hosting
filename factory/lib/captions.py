"""Word-by-word captions (house style) + colour grade string.
make_captions(highlight={'word',...}, merges=[(('five','hundred'),'500')], line_styles={'5': 'rule', '14': 'voice2'},
              teaser='WAIT FOR THE MIRROR...', end_text='THE END', night=[('night','wink')], dusk=[], look='night')
"""
import json, re
STYLES = {'rule': r'\c&H2020FF&\fs130', 'voice2': r'\c&HFFD8B0&\i1', 'voice3': r'\c&HB469FF&\i1', 'whisper': r'\i1\fs96\c&HDDDDDD&'}
def ts(x):
    x = max(0, x); h = int(x//3600); m = int(x % 3600//60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'
def make_captions(highlight=(), merges=(), line_styles=None, teaser=None, end_text='THE END', night=(), dusk=(), look=None,
                  words='words.json', timeline='timeline.json', out_ass='caps.ass', out_grade='grade.txt',
                  case=None, labels=(), places=(), end_stamp=None, hook=None, hook_end=2.8, ask=None):
    """DOCUMENTARY MODE (the page identity) is on when case=(number, title, subtitle) is given:
       - case card top-left for the first 3.5 s:  CASE FILE #014 / DYATLOV PASS / URAL MOUNTAINS, USSR · 1959
       - captions in calm 1-3 word phrases (no bounce), key words amber
       - labels=[('4','7','CONFIRMED'), ('15','17','THEORY'), ...]: a chip top-left while those lines play
         (use CONFIRMED / WITNESS CLAIM / THEORY / LEGEND / UNVERIFIED / OFFICIAL FINDING)
       - places=[('shotname', 'KHOLAT SYAKHL · 1 FEB 1959')]: typewriter location stamp at the start of a shot
       - end_stamp='UNSOLVED' (or 'CASE OPEN', 'NEVER EXPLAINED'): red stamp instead of THE END
       - hook='46,000 MILES ALONE.\\NTHEN GONE.': BIG centred headline from frame 1 to hook_end s (retention fix 2026-12-18:
         viewers decide in ~1.5 s; the small case card alone did not stop the scroll). The case card then starts after the hook.
       - ask='STORM or STEAMER?': the one-word comment question, big on screen during the last 4 s before the stamp"""
    W = json.load(open(words)); TL = json.load(open(timeline))
    SH = {s['name']: (s['a']/30, s['b']/30) for s in TL['shots']}
    line_styles = line_styles or {}
    norm = lambda w: re.sub(r'\W', '', w).lower()
    out = []; i = 0
    while i < len(W):
        for k, v in merges:
            n = len(k)
            if tuple(norm(w[2]) for w in W[i:i+n]) == tuple(k):
                out.append((W[i][0], W[i+n-1][1], v, W[i][3])); i += n; break
        else:
            out.append(tuple(W[i])); i += 1
    HL = set(highlight)
    ev = []
    if case:
        return _doc(out, W, TL, SH, HL, norm, line_styles, case, labels, places, end_stamp or 'UNSOLVED', teaser, night, look, out_ass, out_grade, hook, hook_end, ask)
    for k, (s, e, w, line) in enumerate(out):
        nxt = out[k+1][0] if k+1 < len(out) else e + 0.6
        end = min(nxt, e + 0.3)
        word = re.sub(r'[.,!?]+$', '', w).replace('...', '').upper()
        tag = STYLES.get(line_styles.get(line, ''), '')
        if not tag and norm(w) in HL: tag = r'\c&H00D7FF&'
        ev.append(f'Dialogue: 0,{ts(s)},{ts(max(end, s+0.12))},Cap,,0,0,0,,{{\\fscx70\\fscy70\\t(0,90,\\fscx110\\fscy110)\\t(90,160,\\fscx100\\fscy100){tag}}}{word}')
    end_t = TL['dur']
    if teaser:
        ev.append(f'Dialogue: 2,{ts(0.2)},{ts(6.5)},Top,,0,0,0,,{{\\pos(540,220)\\fad(200,300)\\c&H00D7FF&}}{teaser}')
    if end_text:
        ev.append(f'Dialogue: 1,{ts(end_t-2.3)},{ts(end_t)},Cap,,0,0,0,,{{\\an8\\pos(540,300)\\fs120\\c&H00D7FF&\\fscx50\\fscy50\\t(0,180,\\fscx100\\fscy100)}}{end_text}')
    hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Top,Poppins,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,2,0,1,7,4,5,40,40,0,1
Style: Cap,Poppins,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,8,5,2,40,40,620,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    open(out_ass, 'w').write(hdr + '\n'.join(ev) + '\n')
    parts = ["eq=saturation=1.06:contrast=1.03"]
    for a, b in night:
        a, b = SH[a][0], SH[b][1]
        parts += [f"eq=brightness=-0.05:saturation=0.88:gamma=0.95:enable='between(t,{a:.3f},{b:.3f})'",
                  f"colorbalance=bs=0.1:bm=0.05:enable='between(t,{a:.3f},{b:.3f})'"]
    for a, b in dusk:
        a, b = SH[a][0], SH[b][1]
        parts += [f"colorbalance=rs=0.12:rm=0.08:bs=-0.08:enable='between(t,{a:.3f},{b:.3f})'"]
    e0 = end_t - 2.4
    parts.append(f"eq=eval=frame:brightness='-1.0*clip((t-{e0:.3f})/0.25,0,1)':enable='gte(t,{e0:.3f})'")
    if look:   # cinematic post look: 'night' | 'horror' | 'warm' | 'neon' | 'day'  (bloom + vignette + grain)
        import os, sys
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from look import cinema_grade
        parts.append(cinema_grade(look))
    open(out_grade, 'w').write(','.join(parts))
    return len(ev)


DOC_HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Poppins,86,&H00F2F2F2,&H00FFFFFF,&H00101010,&H90000000,-1,0,0,0,100,100,1,0,1,5,3,2,60,60,600,1
Style: Type,Courier 10 Pitch,46,&H00E8EEF2,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,3,0,1,3,2,7,70,70,150,1
Style: Chip,Courier 10 Pitch,40,&H00101010,&H00FFFFFF,&H0060C8F0,&H0060C8F0,-1,0,0,0,100,100,4,0,3,10,0,7,70,70,150,1
Style: Stamp,Courier 10 Pitch,150,&H002A2AD8,&H00FFFFFF,&H002A2AD8,&H00000000,-1,0,0,0,100,100,8,0,1,3,0,5,40,40,0,1
Style: Top,Poppins,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,2,0,1,5,3,5,40,40,0,1
Style: Hook,Poppins,92,&H00FFFFFF,&H00FFFFFF,&H00101010,&HA0000000,-1,0,0,0,100,100,1,0,1,7,4,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
CHIP_COL = {'CONFIRMED': '&H0060C8F0&', 'OFFICIAL FINDING': '&H0060C8F0&', 'WITNESS CLAIM': '&H00F0C890&', 'THEORY': '&H0040B8F8&',
            'LEGEND': '&H00E0A0C8&', 'UNVERIFIED': '&H008080F0&', 'SPECULATION': '&H008080F0&'}

def _doc(out, W, TL, SH, HL, norm, line_styles, case, labels, places, end_stamp, teaser, night, look, out_ass, out_grade, hook=None, hook_end=2.8, ask=None):
    import re
    ev = []
    # 1-3 word phrases, never across lines, break after punctuation
    chunks = []; cur = []
    for k, w in enumerate(out):
        cur.append(w)
        nxt = out[k+1] if k+1 < len(out) else None
        if len(cur) >= 3 or re.search(r'[.,?!:;]$|\.\.\.$', w[2]) or nxt is None or nxt[3] != w[3] or (nxt[0] - w[1]) > 0.35:
            chunks.append(cur); cur = []
    for i, ch in enumerate(chunks):
        s = ch[0][0]; e = ch[-1][1]
        nxt = chunks[i+1][0][0] if i+1 < len(chunks) else e + 0.6
        end = min(nxt, e + 0.35)
        tag = STYLES.get(line_styles.get(ch[0][3], ''), '')
        words_ = []
        for w in ch:
            t = re.sub(r'[,]+$', '', w[2]).replace('...', '\u2026').upper().rstrip('.')
            if norm(w[2]) in HL and not tag: t = '{\\c&H40B8F8&}' + t + '{\\c&HF2F2F2&}'
            words_.append(t)
        ev.append(f'Dialogue: 0,{ts(s)},{ts(max(end, s+0.2))},Sub,,0,0,0,,{{\\fad(60,60){tag}}}' + ' '.join(words_))
    num, title, sub = case
    c0 = 0.0
    if hook:
        ev.append(f'Dialogue: 5,{ts(0.0)},{ts(hook_end)},Hook,,0,0,0,,{{\\pos(540,520)\\fad(0,200)}}{hook.upper()}')
        c0 = hook_end - 0.1
    ev.append(f'Dialogue: 2,{ts(c0 + 0.15)},{ts(c0 + 3.6)},Type,,0,0,0,,{{\\fad(150,250)\\pos(70,150)\\fs38\\c&H40B8F8&}}CASE FILE #{num}')
    ev.append(f'Dialogue: 2,{ts(c0 + 0.3)},{ts(c0 + 3.6)},Type,,0,0,0,,{{\\fad(150,250)\\pos(70,200)\\fs62}}{title.upper()}')
    ev.append(f'Dialogue: 2,{ts(c0 + 0.45)},{ts(c0 + 3.6)},Type,,0,0,0,,{{\\fad(150,250)\\pos(70,280)\\fs36\\c&HB0B8C0&}}{sub.upper()}')
    VO = {v['line']: v for v in TL['vo']}
    for a, b, kind in labels:
        t0 = VO[a]['start'] - 0.1; t1 = VO[b]['start'] + VO[b]['dur'] + 0.2
        col = CHIP_COL.get(kind, '&H0060C8F0&')
        ev.append(f'Dialogue: 3,{ts(t0)},{ts(t1)},Chip,,0,0,0,,{{\\fad(120,120)\\pos(70,{380 if t0 < c0 + 3.8 else 150})\\3c{col}\\4c{col}}} {kind} ')
    for shot, txt in places:
        a = SH[shot][0]
        ev.append(f'Dialogue: 2,{ts(a + 0.1)},{ts(a + 2.6)},Type,,0,0,0,,{{\\fad(100,300)\\an1\\pos(70,1110)\\fs40}}{txt.upper()}')
    if teaser and not hook:
        ev.append(f'Dialogue: 2,{ts(3.7)},{ts(7.5)},Type,,0,0,0,,{{\\fad(200,300)\\pos(70,150)\\fs40\\c&H40B8F8&}}{teaser.upper()}')
    end_t = TL['dur']
    if ask:
        ev.append(f'Dialogue: 5,{ts(end_t-6.4)},{ts(end_t-2.4)},Hook,,0,0,0,,{{\\pos(540,520)\\fad(150,150)\\c&H40B8F8&}}{ask.upper()}')
    ev.append(f'Dialogue: 4,{ts(end_t-2.3)},{ts(end_t)},Stamp,,0,0,0,,{{\\pos(540,900)\\frz8\\fscx160\\fscy160\\alpha&H40&\\t(0,140,\\fscx100\\fscy100\\alpha&H00&)\\bord6}}{end_stamp}')
    ev.append(f'Dialogue: 4,{ts(end_t-2.1)},{ts(end_t)},Type,,0,0,0,,{{\\fad(200,0)\\an5\\pos(540,1040)\\fs40}}CASE FILE #{num}')
    open(out_ass, 'w').write(DOC_HDR + '\n'.join(ev) + '\n')
    parts = ["eq=saturation=1.0:contrast=1.02"]
    for a, b in night:
        a, b = SH[a][0], SH[b][1]
        parts += [f"eq=brightness=-0.04:enable='between(t,{a:.3f},{b:.3f})'"]
    e0 = end_t - 2.4
    parts.append(f"eq=eval=frame:brightness='-0.85*clip((t-{e0:.3f})/0.3,0,1)':enable='gte(t,{e0:.3f})'")
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from look import cinema_grade
    parts.append(cinema_grade(look or 'case'))
    open(out_grade, 'w').write(','.join(parts))
    return len(ev)
