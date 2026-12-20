import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from audio import *
A = Reel('timeline.json', 'lines.txt', 'vo')
def bloop(x, dur=1.6, g=0.22, f0=38, f1=95):
    # a low, rising underwater tone (a stylised "bloop"; not the NOAA recording)
    t = A.t - x; m = (t >= 0) & (t < dur); u = np.clip(t/dur, 0, 1)
    ph = 2*np.pi*(f0*t + (f1 - f0)*t*u/2)
    e = np.sin(np.pi*u)**1.5
    A.sfx += np.where(m, np.sin(ph)*e, 0)*g
    A.sfx += A.lp(A.noise(), 160)*np.where(m, e, 0)*g*0.25
A.music_track()
A.cut_whooshes(g=0.05)
bloop(0.15, 2.4, g=0.2)                              # under the hook, from frame 1
A.typewriter(2.9)                                    # case card after the hook
for s in ('map', 'listen', 'sea', 'ice'): A.typewriter(A.SH[s][0] + 0.2, n=6, g=0.09)
bloop(A.vfs('e1', 0.92), 1.1, g=0.28, f0=60, f1=180) # the sped-up "bloop"
A.wind(A.SH['whale'][0], A.SH['whale'][1], g=0.12)
A.rumble(A.SH['sea'][0], A.SH['sea'][1], g=0.5)
A.riser(A.vfs('r1', 0.9), 1.2, g=0.08); A.hit(A.vfs('r1', 0.95), 0.6)
A.paper(A.SH['doc'][0] + 0.1)
A.pin(A.SH['board1'][0] + 0.3); A.pin(A.SH['board2'][0] + 0.3)
A.wind(A.SH['ice'][0], A.SH['ice'][1], g=0.18)
A.rumble(A.SH['ice'][0] + 1.3, A.SH['ice'][0] + 3.5, g=1.2)   # the ice cracking
A.hit(A.SH['ice'][0] + 1.35, 0.5)
A.stamp(A.DUR - 2.4)
A.end_hit()
A.save('mix.wav')
