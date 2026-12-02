import numpy as np, soundfile as sf, re, json
from scipy.signal import butter, sosfilt
SR = 24000; FPS = 30
TL = json.load(open('/home/claude/hum/timeline.json'))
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
texts = {l.split('|')[0]: l.rstrip('\n').split('|')[3] for l in open('/home/claude/hum/lines.txt') if l.strip()}
vo = np.zeros(N); words = []
for key, v in VO.items():
    a, sr = sf.read(f'/home/claude/hum/vo/{key}.wav')
    if a.ndim > 1: a = a.mean(1)
    s0 = int(v['start']*SR); m = min(len(a), N - s0); vo[s0:s0+m] += a[:m]
    e_ = np.convolve(np.abs(a), np.ones(480)/480, 'same'); act = np.where(e_ > 0.02*e_.max())[0]
    t0, t1 = act[0]/SR, act[-1]/SR
    toks = texts[key].split()
    wts = [len(re.sub(r'\W', '', x)) + 2 + (5 if re.search(r'[.,?]$', x) else 0) + (8 if x.endswith('...') else 0) for x in toks]
    cum = np.concatenate([[0], np.cumsum(wts)])/sum(wts)
    for k, x in enumerate(toks):
        words.append((v['start'] + t0 + cum[k]*(t1 - t0), v['start'] + t0 + cum[k+1]*(t1 - t0), x, key))
words.sort(); json.dump(words, open('/home/claude/hum/words.json', 'w'))

# ---------------- the town's hum (a hummed folk tune, many voices)
MEL = [(0, 1), (2, 1), (4, 2), (2, 1), (0, 1), (-3, 2), (-1, 1), (0, 1), (2, 2), (4, 1), (5, 1), (4, 2), (2, 2), (0, 4)]  # (semitone from D, beats)
BEAT = 60/84
def melody_f0(base, t0=0.0, jitter=0.0):
    f = np.zeros(N); x = t0 + jitter; i = 0
    while x < DUR:
        s, d = MEL[i % len(MEL)]; a = int(max(0, x)*SR); b = int(min(DUR, x + d*BEAT)*SR)
        if b > a: f[a:b] = base*2**(s/12)
        x += d*BEAT; i += 1
    # glide between notes
    k = int(0.06*SR); f = np.convolve(f, np.ones(k)/k, 'same')
    return f
def hum_voice(base, jitter, vib=5.2, seed=0):
    r = np.random.default_rng(seed)
    f = melody_f0(base*2**(r.uniform(-12, 12)/1200), jitter=jitter)
    f = f*(1 + 0.006*np.sin(2*np.pi*(vib + r.uniform(-0.6, 0.6))*t + r.uniform(0, 6)))
    ph = 2*np.pi*np.cumsum(f)/SR
    y = sum(np.sin(h*ph)/(h**1.3) for h in range(1, 10))
    y = lp(y, 750) + 0.6*bp(y, 200, 340)          # closed-mouth "mmm"
    return y
voices = []
for i in range(10):
    base = 146.8 if i % 2 else 293.7
    voices.append(hum_voice(base, rng.uniform(-0.03, 0.03), seed=i)*rng.uniform(0.6, 1.0))
crowd = sum(voices)/6.0
mayor_v = hum_voice(130.8, 0.0, vib=4.5, seed=99)*0.9
# level of the town hum over the story
lvl = np.ones(N)*0.9
na, nb = SH['night'][0], SH['breath'][1]
lvl = np.where((t >= na) & (t < nb), 0.45, lvl)                                   # asleep, still humming softly
qa = SH['quiet'][0]; ma = SH['mayor'][0]
lvl = np.where((t >= qa) & (t < ma), 0.9 - 0.75*np.clip((t - qa)/(ma - qa), 0, 1), lvl)
crack = np.ones(N)
for x in np.arange(SH['tired'][0], ma, 0.37):
    if rng.random() < 0.5: crack *= 1 - win(x, x + rng.uniform(0.08, 0.25), 0.02)
lvl = np.where((t >= ma), 0.0, lvl)
ca = SH['cheer'][0] + 1.0
lvl = np.where(t >= ca, np.clip((t - ca)/1.0, 0, 1)*1.0, lvl)
lvl = np.where(t >= SH['official'][0], 0.35, lvl)
lvl = np.where(t >= SH['bother'][0], 0.25, lvl)
lvl = np.where(t >= vfs('24', 1.0), 0.0, lvl)
crowd = crowd*lvl*crack
# the mayor: alone, then stops mid-note
stop_t = vfs('12', 0.4)
mayor = mayor_v*win(ma, stop_t, 0.02)*0.5
# ---------------- the giant's hum (very deep, slow, answers at night)
def giant_hum(g_env):
    f = 41.2*(1 + 0.01*np.sin(2*np.pi*0.15*t))
    ph = 2*np.pi*np.cumsum(f)/SR
    y = sum(np.sin(h*ph)/(h**1.1) for h in range(1, 14))
    y = lp(y, 420) + lp(noise(), 90)*0.5
    breath = 0.6 + 0.4*np.sin(2*np.pi*0.18*t)
    return y*breath*g_env
g1 = win(vfs('7', 0.75), SH['breath'][1], 0.8)*1.0 + win(SH['quiet'][0], vfs('14', 0.6), 0.6)*ramp(SH['quiet'][0], vfs('14', 0.6), 0.25, 0.35)
g2 = np.clip((t - (SH['close'][0] + 2.0))/2.0, 0, 1)*np.where(t < SH['final'][1] - 2.0, 1, 0)
giant = giant_hum(g1*0.55 + g2*0.45)

sfx = np.zeros(N)
def hit(x, g=1.0, f=46):
    global sfx
    sfx += np.sin(2*np.pi*f*t)*env(x, 2.2, 0.003, 0.6)*g + lp(noise(), 220)*env(x, 0.8, 0.003, 0.2)*g*0.8
# day ambience: birds, a far dog bark is replaced by a dog's hum (comic)
day = np.where((t < na) | ((t > SH['quiet'][0]) & (t < SH['mayor'][0])) | (t > SH['cheer'][0]), 1.0, 0.0)*np.where(t < SH['final'][0], 1, 0)
for x in np.arange(1.0, DUR, 2.3):
    if day[int(x*SR)] and rng.random() < 0.6:
        for k in range(3):
            st = x + k*0.12; sfx += np.sin(2*np.pi*(3000*t + 2200*np.clip(t - st, 0, 0.08)))*env(st, 0.08, 0.005, 0.03)*0.03
dog_t = vfs('3', 0.8)
dogf = 520*(1 + 0.03*np.sin(2*np.pi*6*t)); ph = 2*np.pi*np.cumsum(dogf)/SR
sfx += lp(np.sin(ph) + 0.4*np.sin(2*ph), 900)*env(dog_t, 1.2, 0.05, 0.5)*0.12
# night crickets
for x in np.arange(na, nb, 0.5):
    sfx += np.sin(2*np.pi*4200*t)*win(x, x + 0.12, 0.01)*(0.5 + 0.5*np.sin(2*np.pi*40*t))*0.012
# silence: almost nothing — a faint room tone so the silence feels huge
# quake
qk = SH['quake'][0]
sfx += lp(noise(), 120)*win(qk - 0.2, SH['eye'][0] + 1.0, 0.3)*2.0
for x in (qk + 0.1, qk + 0.6, qk + 1.1): sfx += lp(noise(), 1500)*env(x, 0.4, 0.002, 0.1)*0.6
hit(qk + 0.05, 1.3, 36)
# eye opening: wet lid sound + sting
eo = vfs('16', 0.55) + 0.3
sfx += lp(noise(), 600)*env(eo, 1.0, 0.2, 0.4)*0.6
hit(eo + 0.6, 1.5, 40)
for f in (1244, 1318, 1397): sfx += np.sin(2*np.pi*f*t + 3*np.sin(2*np.pi*6*t))*env(eo + 0.6, 2.5, 0.02, 0.9)*0.035
# giant breathing during reveal / lullaby (awake)
for x in np.arange(SH['reveal'][0], SH['whistle'][1], 3.2):
    sfx += lp(noise(), 300)*(np.sin(np.pi*np.clip((t - x)/2.6, 0, 1))**2)*win(x, x + 2.6, 0.05)*1.2
# ---------------- whistle lullaby (original tune)
WH = [(7, 1), (4, 1), (2, 2), (4, 1), (7, 1), (9, 2), (7, 1), (4, 1), (2, 1), (0, 1), (2, 3)]
def whistle(t0, gain=1.0, length=None):
    f = np.zeros(N); x = t0; i = 0; e = np.zeros(N)
    end = t0 + (length if length else sum(d for _, d in WH)*0.55)
    while x < end - 0.05:
        s, d = WH[i % len(WH)]; dd = d*0.55
        a = int(x*SR); b = int(min(end, x + dd)*SR)
        f[a:b] = 1046.5*2**(s/12); e[a:b] = 1.0; x += dd; i += 1
    k = int(0.04*SR); f = np.convolve(f, np.ones(k)/k, 'same'); e = np.convolve(e, np.ones(k)/k, 'same')
    f = f*(1 + 0.012*np.sin(2*np.pi*5.5*t))
    y = np.sin(2*np.pi*np.cumsum(f)/SR) + bp(noise(), 1500, 4000)*0.08
    return y*e*gain
w0 = vfs('19', 1.0) + 0.3
whist = whistle(w0, 0.22) + whistle(SH['official'][0] + 0.5, 0.1, length=4.0)
whist += reverb(whist*0.4, 1.0)
# cheer
for k in range(40):
    x = ca - 0.8 + rng.uniform(0, 3.0)
    sfx += bp(noise(), rng.uniform(400, 900), rng.uniform(1500, 3000))*env(x, rng.uniform(0.4, 1.0), 0.05, 0.3)*0.12
for x in np.arange(ca - 0.5, SH['cheer'][1], 0.25): sfx += hp(noise(), 2000)*env(x + rng.uniform(0, 0.1), 0.04, 0.001, 0.01)*0.25   # claps
# final: the ground eye
ge = vfs('24', 1.0) + 10/30
sfx += lp(noise(), 70)*np.clip((t - (ge - 2.5))/2.5, 0, 1)*win(ge - 2.5, DUR - 0.6, 0.2)*2.0   # something enormous
hit(ge + 0.5, 1.8, 30)
sfx += reverb(lp(noise(), 600)*env(ge + 0.5, 0.4, 0.002, 0.08)*1.5, 2.0)

# ---------------- suspense score (under the middle of the story)
music = np.zeros(N)
pad_env = win(SH['night'][0], SH['eye'][0] + 2.0, 1.0)*ramp(SH['night'][0], SH['eye'][0], 0.4, 1.0)
pad_env *= 1 - 0.85*win(SH['silent'][0], SH['outside'][1], 0.3)     # the silence must be silent
for semi in (0, 3, 7):
    f = 73.4*2**(semi/12)
    music += (np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*f*1.004*t))*pad_env*0.03
# slow ticking pulse while the town fades
for x in np.arange(SH['quiet'][0], SH['stop'][1], 0.71):
    music += np.sin(2*np.pi*55*t)*env(x, 0.25, 0.004, 0.08)*0.35
# warm resolution after the eye closes
for semi in (0, 4, 7, 12):
    f = 146.8*2**(semi/12); music += np.sin(2*np.pi*f*t)*win(SH['close'][0] + 1.0, SH['official'][1], 1.0)*0.012
# eerie end
for f in (622, 659, 698): music += np.sin(2*np.pi*f*t)*win(SH['bother'][0], ge + 0.4, 0.8)*0.012

# ---------------- mix
venv = np.convolve(np.abs(vo), np.ones(4800)/4800, 'same')
duck = 1 - 0.6*np.clip(venv/0.025, 0, 1); duck = np.convolve(duck, np.ones(2400)/2400, 'same')
room = reverb(vo, 0.4); room *= 0.08*np.abs(vo).max()/max(1e-6, np.abs(room).max())
bed = crowd*0.55 + mayor*0.6 + giant*0.9 + whist + music + sfx*0.7
mix = (vo + room)*1.35 + bed*duck
mix /= np.abs(mix).max()/0.92
end_cut = DUR - 0.5
sf.write('/home/claude/hum/mix.wav', mix*np.clip((DUR - t)/0.5, 0, 1), SR)
print('ok', len(words), 'stop', round(stop_t, 2), 'ge', round(ge, 2))
