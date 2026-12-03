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
                  words='words.json', timeline='timeline.json', out_ass='caps.ass', out_grade='grade.txt'):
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
