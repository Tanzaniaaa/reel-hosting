"""shots.json: [["name", ["lineid", ...], pre_s, post_s], ...]  ->  timeline.json (frames at 30 fps)"""
import json, sys, soundfile as sf
FPS = 30
SHOTS = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'shots.json'))
t = 0.0; shots = []; vo = []
for name, lines, pre, post in SHOTS:
    st = t; t += pre
    for l in lines:
        d = sf.info(f'vo/{l}.wav').duration; vo.append({'line': l, 'start': round(t, 3), 'dur': d}); t += d + 0.25
    t += post; shots.append({'name': name, 'a': round(st*FPS), 'b': round(t*FPS)})
for i in range(1, len(shots)): shots[i]['a'] = shots[i-1]['b']
json.dump({'shots': shots, 'vo': vo, 'frames': shots[-1]['b'], 'dur': shots[-1]['b']/FPS}, open('timeline.json', 'w'), indent=1)
print(' '.join(f"{s['name']}:{s['a']}-{s['b']}" for s in shots)); print('total', round(shots[-1]['b']/FPS, 1), 's')
