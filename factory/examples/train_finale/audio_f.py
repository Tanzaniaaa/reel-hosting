import numpy as np, soundfile as sf, re, json
from scipy.signal import butter, sosfilt
SR = 24000; FPS = 30
TL = json.load(open('/home/claude/ep5f/timeline.json'))
SHf = {s['name']: (s['a'], s['b']) for s in TL['shots']}
SH = {k: (a/FPS, b/FPS) for k, (a, b) in SHf.items()}
VO = {v['line']: v for v in TL['vo']}
DUR = TL['dur']; N = int(SR*DUR); t = np.arange(N)/SR
rng = np.random.default_rng(9)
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
noise = lambda: rng.standard_normal(N)
def reverb(x, decay=1.2):
    ir_n = int(decay*SR); ir = rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR/(decay/5))
    return np.convolve(x, lp(ir, 3000)/np.abs(ir).sum()*40, 'full')[:len(x)]


texts = {l.split('|')[0]: l.rstrip('\n').split('|')[3] for l in open('/home/claude/ep5f/lines.txt') if l.strip()}
vo = np.zeros(N); words = []
for key, v in VO.items():
    a, sr = sf.read(f'/home/claude/ep5f/vo/{key}.wav')
    if a.ndim > 1: a = a.mean(1)
    s0 = int(v['start']*SR); m = min(len(a), N - s0); vo[s0:s0+m] += a[:m]*0.95
    e_ = np.convolve(np.abs(a), np.ones(480)/480, 'same'); act = np.where(e_ > 0.02*e_.max())[0]
    t0, t1 = act[0]/SR, act[-1]/SR
    toks = texts[key].split()
    wts = [len(re.sub(r'\W', '', x)) + 2 + (5 if re.search(r'[.,?]$', x) else 0) + (8 if x.endswith('...') else 0) for x in toks]
    cum = np.concatenate([[0], np.cumsum(wts)])/sum(wts)
    for k, x in enumerate(toks):
        words.append((v['start'] + t0 + cum[k]*(t1 - t0), v['start'] + t0 + cum[k+1]*(t1 - t0), x, key))
words.sort(); json.dump(words, open('/home/claude/ep5f/words.json', 'w'))
fr = lambda f: f/FPS
def vfs(line, frac=0.0): return VO[line]['start'] + frac*VO[line]['dur']
def hit(x, g=1.0, f=46):
    global sfx
    sfx += np.sin(2*np.pi*f*t)*env(x, 2.0, 0.003, 0.5)*g + lp(noise(), 220)*env(x, 0.7, 0.003, 0.18)*g*0.8
def clack(x, g=1.0, bright=2500):
    global sfx
    sfx += lp(noise(), bright)*env(x, 0.12, 0.002, 0.035)*g
sfx = np.zeros(N)
end_hit = DUR - 2.6
P = {k: SH[k] for k in SH}
# --- train sounds: inside the cab (muffled) and outside shots (bright)
def train(a, b, g, bright):
    global sfx
    x = a
    while x < b:
        clack(x, g, bright); clack(x + 0.1, g*0.8, bright); x += 0.42
    sfx += lp(noise(), 140)*win(a, b, 0.2)*g*0.9
for nm in ('sit', 'notracks', 'old5', 'heroq', 'old7', 'door501'): train(P[nm][0], P[nm][1], 0.35, 900)
for a_, b_ in ((vfs('10', 0.45), P['aerial'][1]), (vfs('15', 0.55), P['knit'][1])): train(a_, b_, 0.8, 2500)
sfx += bp(noise(), 150, 1100)*(win(vfs('10', 0.45), P['aerial'][1], 0.3) + win(vfs('15', 0.55), P['knit'][1], 0.3) + win(P['thread'][0], P['thread'][1], 0.3))*0.25
# --- knitting clicks in Grandma's room
for nm, per in (('opener', 0.2), ('grandma', 0.1), ('scarf', 0.1), ('knit', 0.2)):
    a_, b_ = P[nm]
    if nm == 'scarf': b_ = vfs('10', 0.45)
    if nm == 'knit': b_ = vfs('15', 0.55)
    for x in np.arange(a_ + 0.1, b_, per): sfx += hp(noise(), 3000)*env(x, 0.03, 0.001, 0.008)*0.22
for x in np.arange(P['final'][0], end_hit, 0.2): sfx += hp(noise(), 3000)*env(x, 0.03, 0.001, 0.008)*0.18
# --- door creak, reveal hits
d0 = vfs('8', 0.8)
sfx += np.sin(2*np.pi*(150*t + 45*np.sin(2*np.pi*8*t)))*env(d0, 1.2, 0.1, 0.5)*0.14
hit(P['grandma'][0] + 0.1, 0.8)
hit(vfs('11', 0.75), 1.3, 40)                     # "...were her scarf"
hit(vfs('14', 0.75), 0.7)                          # "Your turn."
hit(end_hit, 1.6, 38); sfx += reverb(lp(noise(), 800)*env(end_hit, 0.3, 0.001, 0.05)*1.2, 1.5)

# --- score: suspense pulse that keeps building, a warm turn, an eerie end
music = np.zeros(N)
bpm = 112; e8 = 60/bpm/2
A = 55.0
prog = [0, 0, 3, 3, -2, -2, 5, 3]   # semitone roots per bar
def bass_note(x, semi, g):
    f = A*2**(semi/12)
    return (np.sign(np.sin(2*np.pi*f*t))*0.6 + np.sin(2*np.pi*2*f*t)*0.4)*env(x, 0.22, 0.004, 0.08)*g
susp_a, susp_b = 0.3, P['gtalk'][0]
k = 0; x = susp_a
while x < susp_b:
    bar = int((x - susp_a)/(8*e8)); root = prog[bar % 8]
    build = min(1.0, 0.45 + 0.55*(x/susp_b))
    music += lp(bass_note(x, root, 0.05*build), 900)
    music += hp(noise(), 6000)*env(x, 0.04, 0.001, 0.01)*0.05*build        # ticking hat
    if k % 4 == 2: music += hp(noise(), 2500)*env(x, 0.08, 0.002, 0.03)*0.06*build
    k += 1; x += e8
# eerie pluck motif over the top
motif = [12, None, 15, 14, None, 10, None, 7]
x = 0.3; k = 0
while x < P['old7'][1]:
    n = motif[k % 8]
    if n is not None:
        f = 220*2**(n/12); music += (np.sin(2*np.pi*f*t) + 0.3*np.sin(4*np.pi*f*t))*env(x, 0.6, 0.003, 0.18)*0.05
    x += e8*2; k += 1
# rising pad toward the reveal
pad_env = np.clip((t - P['door501'][0])/(vfs('11', 0.75) - P['door501'][0]), 0, 1)*np.where(t < vfs('11', 0.75), 1, 0)
for semi in (0, 3, 7, 10):
    f = 220*2**(semi/12)
    sq = np.sign(np.sin(2*np.pi*f*t)) + np.sign(np.sin(2*np.pi*f*1.006*t))
    music += (lp(sq, 900)*(1 - pad_env) + lp(sq, 3400)*pad_env)*pad_env*0.012
# big chord at the reveal, ringing out
rv = vfs('11', 0.75)
for semi in (0, 7, 12, 15, 19):
    f = 110*2**(semi/12); music += np.sin(2*np.pi*f*t)*env(rv, 5.0, 0.02, 2.2)*0.03
# warm, gentle Grandma section (major), then music box over the knitting
for semi in (0, 4, 7, 12):
    f = 196*2**(semi/12); music += np.sin(2*np.pi*f*t)*win(P['gtalk'][0] + 0.3, P['knit'][1], 0.8)*0.012
box_notes = [76, 79, 76, 72, 74, 76, 72, None]
x = P['knit'][0]; k = 0
while x < P['knit'][1]:
    n = box_notes[k % 8]
    if n is not None:
        f = 440*2**((n - 69)/12); music += (np.sin(2*np.pi*f*t) + 0.4*np.sin(4*np.pi*f*t))*env(x, 1.0, 0.002, 0.3)*0.045
    x += 0.3; k += 1
# eerie ending: low drone + dissonance swelling on "Don't pull it", then silence
eer = np.clip((t - P['thread'][0])/3.0, 0, 1)*np.where(t < end_hit, 1, 0)
music += (np.sin(2*np.pi*55*t) + 0.5*np.sin(2*np.pi*58.3*t))*eer*0.06
sw = np.clip((t - vfs('17'))/max(0.1, end_hit - vfs('17')), 0, 1)*np.where(t < end_hit, 1, 0)
for f in (622, 659, 698): music += np.sin(2*np.pi*f*t)*sw*0.03
music *= np.where(t < end_hit, 1, 0)
venv = np.convolve(np.abs(vo), np.ones(4800)/4800, 'same')          # 0.2 s window: smooth ducking
duck = 1 - 0.68*np.clip(venv/0.025, 0, 1)
duck = np.convolve(duck, np.ones(2400)/2400, 'same')
room = reverb(vo, 0.5)                                               # a little space so the voice sits in the scene
room *= 0.12*np.abs(vo).max()/max(1e-6, np.abs(room).max())
mix = (vo + room)*1.45 + music*duck*0.8 + sfx*duck*0.5
mix /= np.abs(mix).max()/0.92
sf.write('/home/claude/ep5f/mix.wav', mix*np.clip((DUR - t)/0.5, 0, 1), SR)
print('ok', len(words))
