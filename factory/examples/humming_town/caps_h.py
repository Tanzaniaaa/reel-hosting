import json, re
W = json.load(open('/home/claude/hum/words.json'))
TL = json.load(open('/home/claude/hum/timeline.json'))
SH = {s['name']: (s['a']/30, s['b']/30) for s in TL['shots']}
merge = [(('five', 'hundred'), '500'), (('two', 'forty', 'seven'), '247'), (('one', 'hundred'), '100'),
         (('two', 'forty', 'eight'), '248'), (('three', 'hundred'), '300'), (('four', 'hundred'), '400'),
         (('four', 'ninety', 'nine'), '499'), (('forty',), '40')]
out = []; i = 0
norm = lambda w: re.sub(r'\W', '', w).lower()
while i < len(W):
    for k, v in merge:
        n = len(k)
        if tuple(norm(w[2]) for w in W[i:i+n]) == k:
            out.append((W[i][0], W[i+n-1][1], v + ('.' if W[i+n-1][2].endswith('.') else ''), W[i][3])); i += n; break
    else:
        out.append(tuple(W[i])); i += 1
HL = {'hums', 'hum', 'humming', 'only', 'doesnt', 'cant', 'dogs', 'law', 'never', 'stop', 'why', 'mom', 'night', 'outside', 'wall', 'back', 'enormous', 'breathing', 'quieter', 'tired', 'mayor', 'silent', 'ground', 'eye', 'head', 'giant', 'lullaby', 'whistle', 'closed', 'cheered', 'whistler', 'bigger', 'asleep', 'never', 'stopped', '500', '247', '100', '248', '300', '400', '499', '40', 'rule', 'last', 'door', 'trains',
      'questions', 'blur', 'nothing', 'good', 'promised', 'flashlight', 'wheel', 'wind', 'forever', 'silent',
      'once', 'obviously', 'grass', 'sky', 'shaking', 'crackled', 'scarf'}
def ts(x):
    h = int(x//3600); m = int(x % 3600//60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'
ev = []
for k, (s, e, w, line) in enumerate(out):
    nxt = out[k+1][0] if k+1 < len(out) else e + 0.6
    end = min(nxt, e + 0.3)
    word = re.sub(r'[.,]+$', '', w).replace('...', '').upper()
    if line == '5':
        col = r'\c&H2020FF&\fs130'
    elif line == '__x':
        col = r'\c&H2020FF&\fs120'
    elif norm(w) in HL:
        col = r'\c&H00D7FF&'
    else:
        col = ''
    ev.append(f'Dialogue: 0,{ts(s)},{ts(max(end, s+0.12))},Cap,,0,0,0,,{{\\fscx70\\fscy70\\t(0,90,\\fscx110\\fscy110)\\t(90,160,\\fscx100\\fscy100){col}}}{word}')
end_t = TL['dur']
ev.append(f'Dialogue: 1,{ts(end_t-2.2)},{ts(end_t)},Cap,,0,0,0,,{{\\an8\\pos(540,300)\\fs120\\c&H00D7FF&\\fscx50\\fscy50\\t(0,180,\\fscx100\\fscy100)}}THE END')
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,8,5,2,40,40,620,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open('/home/claude/hum/caps.ass', 'w').write(hdr + '\n'.join(ev) + '\n')
n0, n1 = SH['night'][0], SH['breath'][1]
o0, o1 = SH['official'][0], SH['bother'][1]
end_t = TL['dur']; e0 = end_t - 2.4
grade = (f"eq=saturation=1.08:contrast=1.03,"
         f"eq=brightness=-0.2:saturation=0.75:gamma=0.85:enable='between(t,{n0:.3f},{n1:.3f})',"
         f"colorbalance=bs=0.14:bm=0.07:rs=-0.06:enable='between(t,{n0:.3f},{n1:.3f})',"
         f"colorbalance=rs=0.12:rm=0.08:bs=-0.08:enable='between(t,{o0:.3f},{o1:.3f})',"
         f"eq=brightness=-0.06:enable='between(t,{o0:.3f},{o1:.3f})',"
         f"eq=eval=frame:brightness='-1.0*clip((t-{e0:.3f})/0.3,0,1)':enable='gte(t,{e0:.3f})'")
open('/home/claude/hum/grade.txt', 'w').write(grade)
print(len(ev))
