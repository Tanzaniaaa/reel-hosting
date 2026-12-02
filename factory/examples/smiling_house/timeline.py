import json, soundfile as sf
FPS = 30
SHOTS = [('hook', ['1'], 0.6, 0.3), ('family', ['2'], 0.2, 0.3), ('hero', ['3'], 0.2, 0.5), ('rule', ['4'], 0.2, 0.1),
 ('sign', ['5'], 0.2, 0.8), ('door', ['6'], 0.2, 0.8), ('burn', ['7'], 0.2, 0.4), ('mirrors', ['8'], 0.2, 0.3),
 ('momirror', ['9'], 0.3, 1.2), ('night', ['10'], 0.3, 0.8), ('keys', ['11'], 0.2, 0.6), ('masks', ['12'], 0.6, 0.6),
 ('real', ['13'], 0.3, 0.8), ('realmom', ['14'], 0.2, 0.5), ('them', ['15'], 0.2, 0.6), ('doorway', ['16'], 0.2, 0.8),
 ('copymom', ['17'], 0.2, 0.6), ('run', ['18'], 0.1, 0.6), ('reflect', ['19'], 0.3, 0.6), ('wasnt', ['20'], 0.2, 1.0),
 ('wink', ['21'], 0.3, 3.0)]
t = 0.0; shots = []; vo = []
for name, lines, pre, post in SHOTS:
    st = t; t += pre
    for l in lines:
        d = sf.info(f'vo/{l}.wav').duration; vo.append({'line': l, 'start': round(t, 3), 'dur': d}); t += d
    t += post; shots.append({'name': name, 'a': round(st*FPS), 'b': round(t*FPS)})
for i in range(1, len(shots)): shots[i]['a'] = shots[i-1]['b']
json.dump({'shots': shots, 'vo': vo, 'frames': shots[-1]['b'], 'dur': shots[-1]['b']/FPS}, open('timeline.json', 'w'), indent=1)
print(' '.join(f"{s['name']}:{s['a']}-{s['b']}" for s in shots)); print('total', shots[-1]['b']/FPS)
