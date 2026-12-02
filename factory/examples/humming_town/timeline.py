import json, soundfile as sf
FPS = 30
SHOTS = [('hook', ['1'], 1.2, 0.3), ('hero', ['2'], 0.2, 0.3), ('trio', ['3'], 0.2, 0.4), ('law', ['4'], 0.2, 0.2),
 ('sign', ['5'], 0.2, 0.8), ('mom', ['6'], 0.2, 0.4), ('night', ['7'], 0.3, 0.6), ('breath', ['8'], 0.2, 1.0),
 ('quiet', ['9'], 0.3, 0.4), ('tired', ['10'], 0.2, 0.4), ('mayor', ['11'], 0.2, 0.4), ('stop', ['12'], 0.2, 1.2),
 ('silent', ['13'], 0.4, 1.4), ('outside', ['14'], 0.3, 1.0), ('quake', ['15'], 0.2, 0.6), ('eye', ['16'], 0.3, 1.2),
 ('reveal', ['17'], 0.2, 1.0), ('lullaby', ['18'], 0.2, 0.4), ('whistle', ['19'], 0.2, 6.5), ('close', ['20'], 0.2, 0.8),
 ('cheer', ['21'], 0.2, 0.6), ('official', ['22'], 0.2, 0.5), ('bother', ['23'], 0.2, 0.3), ('final', ['24'], 0.3, 4.2)]
t = 0.0; shots = []; vo = []
for name, lines, pre, post in SHOTS:
    st = t; t += pre
    for k, l in enumerate(lines):
        d = sf.info(f'vo/{l}.wav').duration
        vo.append({'line': l, 'start': round(t, 3), 'dur': d}); t += d
    t += post; shots.append({'name': name, 'a': round(st*FPS), 'b': round(t*FPS)})
for i in range(1, len(shots)): shots[i]['a'] = shots[i-1]['b']
json.dump({'shots': shots, 'vo': vo, 'frames': shots[-1]['b'], 'dur': shots[-1]['b']/FPS}, open('timeline.json', 'w'), indent=1)
print(' '.join(f"{s['name']}:{s['a']}-{s['b']}" for s in shots)); print('total', shots[-1]['b']/FPS)
