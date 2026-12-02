import numpy as np, soundfile as sf, re, json
from scipy.signal import butter, sosfilt
SR = 24000; FPS = 30
TL = json.load(open('/home/claude/smile/timeline.json'))
SHf = {s['name']: (s['a'], s['b']) for s in TL['shots']}
SH = {k: (a/FPS, b/FPS) for k, (a, b) in SHf.items()}
VO = {v['line']: v for v in TL['vo']}
DUR = TL['dur']; N = int(SR*DUR); t = np.arange(N)/SR
rng = np.random.default_rng(12)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def env(start, length, attack=0.005, decay=None):
    e = np.zeros(N); s = int(start*SR); n = int(length*SR)
    if s >= N or n <= 0 or s < 0: return e
    x = np.arange(n)/SR; seg = np.minimum(1, x/max(attack, 1e-4))
    if decay: seg = seg*np.exp(-x/decay)
    m = min(n, N - s); e[s:s+m] = seg[:m]; return e
def win(a, b, fade=0.2): return np.clip((t - a)/fade, 0, 1)*np.clip((b - t)/fade, 0, 1)
def ramp(a, b, v0, v1): return np.where(t < a, v0, np.where(t > b, v1, v0 + (v1 - v0)*(t - a)/max(1e-6, b - a)))
noise = lambda: rng.standard_normal(N)
def vfs(line, frac=0.0): return VO[line]['start'] + frac*VO[line]['dur']
def reverb(x, decay=1.2):
    ir_n = int(decay*SR); ir = rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR/(decay/5))
    return np.convolve(x, lp(ir, 3000)/np.abs(ir).sum()*40, 'full')[:len(x)]

# ---------------- voice + words
texts = {l.split('|')[0]: l.rstrip('\n').split('|')[3] for l in open('/home/claude/smile/lines.txt') if l.strip()}
vo = np.zeros(N); words = []
for key, v in VO.items():
    a, sr = sf.read(f'/home/claude/smile/vo/{key}.wav')
    if a.ndim > 1: a = a.mean(1)
    s0 = int(v['start']*SR); m = min(len(a), N - s0); vo[s0:s0+m] += a[:m]
    e_ = np.convolve(np.abs(a), np.ones(480)/480, 'same'); act = np.where(e_ > 0.02*e_.max())[0]
    t0, t1 = act[0]/SR, act[-1]/SR
    toks = texts[key].split()
    wts = [len(re.sub(r'\W', '', x)) + 2 + (5 if re.search(r'[.,?]$', x) else 0) + (8 if x.endswith('...') else 0) for x in toks]
    cum = np.concatenate([[0], np.cumsum(wts)])/sum(wts)
    for k, x in enumerate(toks):
        words.append((v['start'] + t0 + cum[k]*(t1 - t0), v['start'] + t0 + cum[k+1]*(t1 - t0), x, key))
words.sort(); json.dump(words, open('/home/claude/smile/words.json', 'w'))


sfx = np.zeros(N); music = np.zeros(N)
def hit(x, g=1.0, f=46):
    global sfx
    sfx += np.sin(2*np.pi*f*t)*env(x, 2.2, 0.003, 0.6)*g + lp(noise(), 220)*env(x, 0.8, 0.003, 0.2)*g*0.8
def sting(x, g=1.0):
    global sfx
    for f in (1244, 1318, 1397): sfx += np.sin(2*np.pi*f*t + 3*np.sin(2*np.pi*6*t))*env(x, 2.2, 0.02, 0.8)*0.035*g
def ding(x, f=1568, g=0.08, d=0.8):
    global sfx
    sfx += (np.sin(2*np.pi*f*t) + 0.4*np.sin(2*np.pi*2.76*f*t))*env(x, d*2, 0.002, d)*g
# ---- creepy music box (the house theme): sweet tune, slightly out of tune
TUNE = [(76, 1), (79, 1), (84, 2), (83, 1), (79, 1), (76, 2), (74, 1), (76, 1), (79, 2), (77, 1), (76, 1), (74, 2), (72, 4)]
def music_box(a, b, g=0.05, detune=0.0, step=0.32):
    global music
    x = a; k = 0
    while x < b:
        n, d = TUNE[k % len(TUNE)]
        f = 440*2**((n - 69 + detune*np.sin(k))/12)
        music += (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2.01*f*t) + 0.1*np.sin(2*np.pi*3*f*t))*env(x, 1.0, 0.002, 0.28)*g
        x += d*step; k += 1
music_box(0.6, SH['mirrors'][0], 0.042, detune=0.25)
music_box(SH['doorway'][0], SH['copymom'][1], 0.045, detune=0.45, step=0.42)     # warped, slower
music_box(SH['wink'][0] + 1.2, DUR - 2.4, 0.035, detune=0.7, step=0.5)
# pads / drones
dr = win(SH['mirrors'][0], SH['wink'][1] - 2.4, 1.0)*ramp(SH['mirrors'][0], SH['masks'][0], 0.5, 1.0)
for f in (55, 58.3, 82.4): music += np.sin(2*np.pi*f*t)*dr*0.04
music += lp(noise(), 300)*dr*0.03
# heartbeat as he opens the door, and when he runs
for a_, b_, per in ((SH['keys'][0], SH['masks'][0] + 0.8, 0.62), (SH['run'][0], SH['wasnt'][1], 0.5)):
    for x in np.arange(a_, b_, per):
        for d, gg in ((0, 1.0), (0.16, 0.7)): sfx += np.sin(2*np.pi*52*t)*env(x + d, 0.2, 0.004, 0.06)*0.6*gg
# ---- scene sounds
for x in np.arange(0.6, SH['family'][1], 1.3): ding(x + rng.uniform(0, 0.3), 2600 + rng.uniform(-200, 200), 0.03, 0.12)   # cutlery
fb = SH['burn'][0]
sfx += hp(noise(), 3000)*win(fb, fb + 2.4, 0.2)*0.12                                 # sizzle
f7 = vfs('7', 0.5)
sfx += bp(noise(), 2000, 7000)*win(f7, SH['burn'][1], 0.3)*0.12                       # rain
sting(SH['momirror'][0] + 0.4, 1.0); hit(SH['momirror'][0] + 0.4, 0.6)
# 3 a.m.: clock chimes three times, then crying behind the door
na = SH['night'][0]
for k in range(3): ding(na + 0.2 + k*0.9, 392, 0.12, 1.2)
def sob(x, g=0.12):
    global sfx
    for k in range(3):
        st = x + k*0.22
        f = 330*(1 - 0.15*np.clip(t - st, 0, 0.2)/0.2)
        ph = 2*np.pi*np.cumsum(f)/SR
        sfx += lp(np.sin(ph) + 0.5*np.sin(2*ph), 1200)*env(st, 0.2, 0.01, 0.07)*g + bp(noise(), 600, 2500)*env(st, 0.15, 0.01, 0.05)*g*0.4
for x in np.arange(vfs('10', 0.55), SH['keys'][1], 1.1): sob(x, 0.07)
for x in np.arange(SH['real'][0], SH['realmom'][1], 1.3): sob(x, 0.08)
# keys, padlock, chains, door
ka = SH['keys'][0]
for k in range(6): ding(ka + 0.2 + k*0.12, 3200 + rng.uniform(-300, 300), 0.03, 0.08)
fk = vfs('11', 1.0)
sfx += hp(noise(), 1500)*env(fk, 0.05, 0.001, 0.015)*0.6
for k in range(5): sfx += lp(noise(), 2500)*env(fk + 0.25 + k*0.06, 0.1, 0.001, 0.03)*0.5          # chains fall
sfx += np.sin(2*np.pi*(140*t + 50*np.sin(2*np.pi*8*t)))*env(SH['masks'][0] + 0.1, 1.4, 0.1, 0.6)*0.14   # creak
hit(SH['masks'][0] + 0.7, 1.0); sting(SH['masks'][0] + 0.7, 0.8)
hit(SH['doorway'][0] + 0.5, 1.2, 40); sting(SH['doorway'][0] + 0.5, 1.0)
# run, slam, lock
for x in np.arange(SH['run'][0], SH['run'][0] + 1.4, 0.17): sfx += bp(noise(), 300, 2500)*env(x, 0.07, 0.002, 0.02)*0.5
sfx += lp(noise(), 900)*env(SH['run'][0] + 1.5, 0.3, 0.001, 0.06)*2.0
sfx += hp(noise(), 2500)*env(SH['run'][0] + 1.8, 0.04, 0.001, 0.01)*0.6
sting(SH['reflect'][0] + 0.3, 1.2)
# the wink: tiny 'ting', then silence, then the end hit
wk = vfs('21', 1.0) + 4/30 + 0.1
ding(wk, 2093, 0.1, 0.5)
end_hit = DUR - 2.4
hit(end_hit, 1.5, 38); sfx += reverb(lp(noise(), 800)*env(end_hit, 0.3, 0.001, 0.05)*1.2, 1.5)
quiet = 1 - win(SH['wasnt'][0], wk - 0.05, 0.2)*0.9
music *= quiet*np.where(t < end_hit + 2.0, 1, 0)


# ================= MYSTERY LAYER (new standard): dark bed, clock, whispers, risers, cut whooshes
def sweep_pad(freqs, g, e):
    sq = sum(np.sign(np.sin(2*np.pi*f*t)) + np.sign(np.sin(2*np.pi*f*1.005*t)) for f in freqs)
    lfo = 0.5 + 0.5*np.sin(2*np.pi*t/9.0)
    return (lp(sq, 500)*(1 - lfo) + lp(sq, 1400)*lfo)*g*e
bed_e = np.clip(t/1.5, 0, 1)*np.where(t < DUR - 2.4, 1, 0)
music += sweep_pad((73.4, 87.3, 110.0, 164.8), 0.004, bed_e)                    # D minor(add9) haze
music += (np.sin(2*np.pi*36.7*t) + 0.5*np.sin(2*np.pi*55*t))*bed_e*0.05          # sub drone
music += hp(noise(), 5000)*bed_e*(0.5 + 0.5*np.sin(2*np.pi*t/7.0))*0.008         # air
for x in np.arange(0.5, DUR - 2.6, 1.0):                                          # tick... tock
    sfx += hp(noise(), 3500)*env(x, 0.02, 0.001, 0.005)*(0.12 if int(x) % 2 else 0.08)
def whisper(x, g=0.06, d=1.2):
    global sfx
    e = env(x, d, 0.15, d/3)*(0.6 + 0.4*np.sin(2*np.pi*7*t))
    sfx += (bp(noise(), 1800, 3200) + 0.6*bp(noise(), 700, 1100))*e*g
for x in (SH['door'][0] + 0.8, SH['night'][0] + 2.0, SH['keys'][0] + 0.5, SH['masks'][0] + 2.5, SH['doorway'][0] + 1.0, SH['reflect'][0] + 0.2):
    whisper(x)
def riser(x_peak, length=1.3, g=0.1):
    global sfx
    e = np.clip((t - (x_peak - length))/length, 0, 1)**2*np.where(t < x_peak, 1, 0)
    sfx += (bp(noise(), 1500, 6000)*0.6 + np.sin(2*np.pi*(300 + 900*e)*t)*0.2)*e*g
for nm in ('sign', 'momirror', 'masks', 'real', 'doorway', 'reflect', 'wink'):
    riser(SH[nm][0] + 0.35)
cuts = [s_['a']/FPS for s_ in TL['shots']][1:]
for x in cuts: sfx += bp(noise(), 400, 2500)*env(x - 0.12, 0.35, 0.12, 0.08)*0.08
hit(0.35, 0.9, 40)
venv = np.convolve(np.abs(vo), np.ones(4800)/4800, 'same')
duck = 1 - 0.6*np.clip(venv/0.025, 0, 1); duck = np.convolve(duck, np.ones(2400)/2400, 'same')
room = reverb(vo, 0.4); room *= 0.08*np.abs(vo).max()/max(1e-6, np.abs(room).max())
mix = (vo + room)*1.35 + (music + sfx*0.7)*duck
mix /= np.abs(mix).max()/0.92
sf.write('/home/claude/smile/mix.wav', mix*np.clip((DUR - t)/0.5, 0, 1), SR)
print('ok', len(words))
