"""Audio toolkit for reels: voice track + word timings, mysterious bed, SFX, music box, mix.
Usage in a reel's audio script:
    from audio import *            (with sys.path including lib/)
    A = Reel('timeline.json', 'lines.txt', 'vo')       # loads voice, writes words.json
    A.music_track(); A.cut_whooshes(); A.riser(A.SH['reveal'][0] + 0.35) ...
    A.save('mix.wav')
"""
import numpy as np, soundfile as sf, re, json
from scipy.signal import butter, sosfilt
SR = 24000; FPS = 30

class Reel:
    def __init__(self, timeline='timeline.json', lines='lines.txt', vo_dir='vo', seed=7):
        self.TL = json.load(open(timeline))
        self.SHf = {s['name']: (s['a'], s['b']) for s in self.TL['shots']}
        self.SH = {k: (a/FPS, b/FPS) for k, (a, b) in self.SHf.items()}
        self.VO = {v['line']: v for v in self.TL['vo']}
        self.DUR = self.TL['dur']; self.N = int(SR*self.DUR); self.t = np.arange(self.N)/SR
        self.rng = np.random.default_rng(seed)
        self.sfx = np.zeros(self.N); self.music = np.zeros(self.N); self.vo = np.zeros(self.N)
        self.end_hit_t = self.DUR - 2.4
        texts = {}
        for l in open(lines):
            if l.strip():
                p = l.rstrip('\n').split('|'); texts[p[0]] = p[-1]
        words = []
        for key, v in self.VO.items():
            a, sr = sf.read(f'{vo_dir}/{key}.wav')
            if a.ndim > 1: a = a.mean(1)
            s0 = int(v['start']*SR); m = min(len(a), self.N - s0); self.vo[s0:s0+m] += a[:m]
            e_ = np.convolve(np.abs(a), np.ones(480)/480, 'same'); act = np.where(e_ > 0.02*e_.max())[0]
            t0, t1 = act[0]/SR, act[-1]/SR
            toks = texts[key].split()
            wts = [len(re.sub(r'\W', '', x)) + 2 + (5 if re.search(r'[.,?!]$', x) else 0) + (8 if x.endswith('...') else 0) for x in toks]
            cum = np.concatenate([[0], np.cumsum(wts)])/sum(wts)
            for k, x in enumerate(toks):
                words.append((v['start'] + t0 + cum[k]*(t1 - t0), v['start'] + t0 + cum[k+1]*(t1 - t0), x, key))
        words.sort(); json.dump(words, open('words.json', 'w'))
        self.words = words

    # ---------------- primitives
    def bp(self, x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
    def lp(self, x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
    def hp(self, x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
    def noise(self): return self.rng.standard_normal(self.N)
    def env(self, start, length, attack=0.005, decay=None):
        N = self.N; e = np.zeros(N); s = int(start*SR); n = int(length*SR)
        if s >= N or n <= 0 or s < 0: return e
        x = np.arange(n)/SR; seg = np.minimum(1, x/max(attack, 1e-4))
        if decay: seg = seg*np.exp(-x/decay)
        m = min(n, N - s); e[s:s+m] = seg[:m]; return e
    def win(self, a, b, fade=0.2): t = self.t; return np.clip((t - a)/fade, 0, 1)*np.clip((b - t)/fade, 0, 1)
    def ramp(self, a, b, v0, v1):
        t = self.t; return np.where(t < a, v0, np.where(t > b, v1, v0 + (v1 - v0)*(t - a)/max(1e-6, b - a)))
    def reverb(self, x, decay=1.2):
        ir_n = int(decay*SR); ir = self.rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR/(decay/5))
        return np.convolve(x, self.lp(ir, 3000)/np.abs(ir).sum()*40, 'full')[:len(x)]
    def vfs(self, line, frac=0.0): return self.VO[line]['start'] + frac*self.VO[line]['dur']
    def tone(self, f): return np.sin(2*np.pi*f*self.t)

    # ---------------- sound effects
    def hit(self, x, g=1.0, f=46):
        self.sfx += self.tone(f)*self.env(x, 2.2, 0.003, 0.6)*g + self.lp(self.noise(), 220)*self.env(x, 0.8, 0.003, 0.2)*g*0.8
    def sting(self, x, g=1.0):
        t = self.t
        for f in (1244, 1318, 1397): self.sfx += np.sin(2*np.pi*f*t + 3*np.sin(2*np.pi*6*t))*self.env(x, 2.2, 0.02, 0.8)*0.035*g
    def ding(self, x, f=1568, g=0.08, d=0.8):
        self.sfx += (self.tone(f) + 0.4*self.tone(2.76*f))*self.env(x, d*2, 0.002, d)*g
    def heartbeat(self, a, b, per=0.62, g=0.6):
        for x in np.arange(a, b, per):
            for d, gg in ((0, 1.0), (0.16, 0.7)): self.sfx += self.tone(52)*self.env(x + d, 0.2, 0.004, 0.06)*g*gg
    def footsteps(self, a, b, per=0.4, g=0.4):
        for x in np.arange(a, b, per): self.sfx += self.bp(self.noise(), 300, 2500)*self.env(x, 0.07, 0.002, 0.02)*g
    def creak(self, x, g=0.14, d=1.2):
        t = self.t; self.sfx += np.sin(2*np.pi*(150*t + 45*np.sin(2*np.pi*8*t)))*self.env(x, d, 0.1, d*0.45)*g
    def slam(self, x, g=1.0):
        b = self.lp(self.noise(), 900)*self.env(x, 0.4, 0.001, 0.06)*2.5*g + self.tone(38)*self.env(x, 1.5, 0.002, 0.35)*1.2*g
        self.sfx += b + self.reverb(b*0.4, 1.2)
    def whisper(self, x, g=0.06, d=1.2):
        e = self.env(x, d, 0.15, d/3)*(0.6 + 0.4*self.tone(7))
        self.sfx += (self.bp(self.noise(), 1800, 3200) + 0.6*self.bp(self.noise(), 700, 1100))*e*g
    def riser(self, x_peak, length=1.3, g=0.1):
        t = self.t; e = np.clip((t - (x_peak - length))/length, 0, 1)**2*np.where(t < x_peak, 1, 0)
        self.sfx += (self.bp(self.noise(), 1500, 6000)*0.6 + np.sin(2*np.pi*(300 + 900*e)*t)*0.2)*e*g
    def cut_whooshes(self, g=0.08):
        for s in self.TL['shots'][1:]:
            x = s['a']/FPS; self.sfx += self.bp(self.noise(), 400, 2500)*self.env(x - 0.12, 0.35, 0.12, 0.08)*g
    def ticks(self, a=0.5, b=None, g=0.1):
        b = b or self.end_hit_t - 0.2
        for x in np.arange(a, b, 1.0): self.sfx += self.hp(self.noise(), 3500)*self.env(x, 0.02, 0.001, 0.005)*(g if int(x) % 2 else g*0.7)
    def birds(self, a, b, every=2.3, g=0.03):
        for x in np.arange(a, b, every):
            if self.rng.random() < 0.6:
                for k in range(3):
                    st = x + k*0.12; t = self.t
                    self.sfx += np.sin(2*np.pi*(3000*t + 2200*np.clip(t - st, 0, 0.08)))*self.env(st, 0.08, 0.005, 0.03)*g
    def wind(self, a, b, g=0.25):
        self.sfx += self.bp(self.noise(), 150, 1200)*(0.6 + 0.4*self.tone(0.21))*self.win(a, b, 0.4)*g
    def rumble(self, a, b, g=1.5):
        self.sfx += self.lp(self.noise(), 120)*self.win(a, b, 0.3)*g
    def sob(self, x, g=0.1):
        t = self.t
        for k in range(3):
            st = x + k*0.22; f = 330*(1 - 0.15*np.clip(t - st, 0, 0.2)/0.2); ph = 2*np.pi*np.cumsum(f)/SR
            self.sfx += self.lp(np.sin(ph) + 0.5*np.sin(2*ph), 1200)*self.env(st, 0.2, 0.01, 0.07)*g + self.bp(self.noise(), 600, 2500)*self.env(st, 0.15, 0.01, 0.05)*g*0.4
    # ---- case-file sounds (the page's documentary signature)
    def typewriter(self, x, n=8, g=0.12, per=0.075):
        for k in range(n):
            st = x + k*per + self.rng.uniform(-0.01, 0.01)
            self.sfx += self.bp(self.noise(), 1200, 5000)*self.env(st, 0.03, 0.001, 0.008)*g + self.tone(180)*self.env(st, 0.04, 0.001, 0.01)*g*0.4
        self.ding(x + n*per + 0.05, f=2093, g=g*0.3, d=0.3)
    def pin(self, x, g=0.2):
        self.sfx += self.hp(self.noise(), 2500)*self.env(x, 0.02, 0.0005, 0.004)*g + self.tone(900)*self.env(x, 0.06, 0.001, 0.015)*g*0.2
    def paper(self, x, g=0.1, d=0.35):
        self.sfx += self.bp(self.noise(), 2000, 7000)*self.env(x, d, 0.03, d*0.4)*(0.6 + 0.4*np.sin(2*np.pi*23*self.t))*g
    def stamp(self, x, g=0.8):
        self.sfx += self.lp(self.noise(), 1500)*self.env(x, 0.12, 0.001, 0.025)*g + self.tone(70)*self.env(x, 0.4, 0.001, 0.1)*g*0.6
    def doc_theme(self, a, b, g=0.03):
        """RETIRED 2026-12-05: do not use (music_track() is the only background music)."""
        seq = [(62, 2), (65, 2), (69, 4), (67, 2), (65, 2), (64, 4), (62, 2), (60, 2), (62, 8)]
        x = a; k = 0
        while x < b:
            n, d = seq[k % len(seq)]; f = 440*2**((n - 69 - 12)/12)
            self.music += (self.tone(f) + 0.5*self.tone(2*f) + 0.2*self.tone(3*f))*self.env(x, 2.5, 0.004, 0.9)*g
            x += d*0.35; k += 1

    def end_hit(self):
        x = self.end_hit_t; self.hit(x, 1.5, 38)
        self.sfx += self.reverb(self.lp(self.noise(), 800)*self.env(x, 0.3, 0.001, 0.05)*1.2, 1.5)

    # ---------------- music
    def music_track(self, path=None, start=0.0, rms=0.035, fade_in=0.8):
        """THE SERIES MUSIC (owner's choice 2026-12-05): 'Apprehensive at Best' (Biz Baz Studio), assets/music/apprehensive_at_best.mp3.
        The ONLY background music on every reel: replaces mystery_bed() and doc_theme(). Loudness-matched under the voice,
        faded in, and faded out into end_hit(). start = offset into the track in seconds."""
        import os, librosa
        path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'music', 'apprehensive_at_best.mp3')
        y, _ = librosa.load(path, sr=SR, mono=True, offset=start)
        if len(y) < self.N: y = np.concatenate([y, np.zeros(self.N - len(y))])
        y = y[:self.N]; y = y*rms/max(1e-6, np.sqrt(np.mean(y[:SR*30]**2)))
        e = np.clip(self.t/fade_in, 0, 1)*np.clip((self.end_hit_t + 0.4 - self.t)/1.2, 0, 1)
        self.music += y*e
    def mystery_bed(self, g=1.0):
        """RETIRED 2026-12-05: do not use (music_track() is the only background music)."""
        t = self.t; e = np.clip(t/1.5, 0, 1)*np.where(t < self.end_hit_t, 1, 0)*g
        sq = sum(np.sign(np.sin(2*np.pi*f*t)) + np.sign(np.sin(2*np.pi*f*1.005*t)) for f in (73.4, 87.3, 110.0, 164.8))
        lfo = 0.5 + 0.5*np.sin(2*np.pi*t/9.0)
        self.music += (self.lp(sq, 500)*(1 - lfo) + self.lp(sq, 1400)*lfo)*0.004*e
        self.music += (self.tone(36.7) + 0.5*self.tone(55))*e*0.05
        self.music += self.hp(self.noise(), 5000)*e*(0.5 + 0.5*np.sin(2*np.pi*t/7.0))*0.008
    TUNE = [(76, 1), (79, 1), (84, 2), (83, 1), (79, 1), (76, 2), (74, 1), (76, 1), (79, 2), (77, 1), (76, 1), (74, 2), (72, 4)]
    def music_box(self, a, b, g=0.045, detune=0.25, step=0.32, tune=None):
        tune = tune or self.TUNE; x = a; k = 0
        while x < b:
            n, d = tune[k % len(tune)]
            f = 440*2**((n - 69 + detune*np.sin(k))/12)
            self.music += (self.tone(f) + 0.35*self.tone(2.01*f) + 0.1*self.tone(3*f))*self.env(x, 1.0, 0.002, 0.28)*g
            x += d*step; k += 1
    def drone(self, a, b, g=0.04):
        e = self.win(a, b, 1.0)
        for f in (55, 58.3, 82.4): self.music += self.tone(f)*e*g
    def pulse(self, a, b, per=0.71, g=0.35):
        for x in np.arange(a, b, per): self.music += self.tone(55)*self.env(x, 0.25, 0.004, 0.08)*g
    def warm_chord(self, a, b, root=146.8, g=0.012):
        for semi in (0, 4, 7, 12): self.music += self.tone(root*2**(semi/12))*self.win(a, b, 1.0)*g
    def eerie(self, a, b, g=0.012):
        for f in (622, 659, 698): self.music += self.tone(f)*self.win(a, b, 0.8)*g

    # ---------------- mix
    def save(self, path='mix.wav', quiet=None):
        vo = self.vo; t = self.t
        venv = np.convolve(np.abs(vo), np.ones(4800)/4800, 'same')
        duck = 1 - 0.6*np.clip(venv/0.025, 0, 1); duck = np.convolve(duck, np.ones(2400)/2400, 'same')
        room = self.reverb(vo, 0.4); room *= 0.08*np.abs(vo).max()/max(1e-6, np.abs(room).max())
        bed = self.music + self.sfx*0.7
        if quiet is not None: bed = bed*quiet
        mix = (vo + room)*1.35 + bed*duck
        mix /= np.abs(mix).max()/0.92
        sf.write(path, mix*np.clip((self.DUR - t)/0.5, 0, 1), SR)
        return path
