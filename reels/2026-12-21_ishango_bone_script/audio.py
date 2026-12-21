import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from audio import *
A = Reel('timeline.json', 'lines.txt', 'vo')
def scratch(x, n=6, gap=0.16, g=0.12):
    # quartz-on-bone notch scratches: short high-passed noise strokes (sound from frame 1)
    nz = A.noise(); hp = nz - A.lp(nz, 1800)
    for k in range(n):
        t = A.t - (x + k*gap); m = (t >= 0) & (t < 0.09)
        e = np.sin(np.pi*np.clip(t/0.09, 0, 1))
        A.sfx += np.where(m, hp*e, 0)*g
A.music_track()
A.cut_whooshes(g=0.05)
scratch(0.05, n=8, gap=0.17, g=0.14)                  # under the hook, from frame 1
A.typewriter(2.9)                                     # case card after the hook
for s in ('map', 'dig', 'carver', 'lake'): A.typewriter(A.SH[s][0] + 0.2, n=6, g=0.09)
A.wind(A.SH['dig'][0], A.SH['dig'][1], g=0.12)
A.riser(A.vfs('r1', 0.6), 1.2, g=0.08); A.hit(A.vfs('r1', 0.98), 0.6)
for k in range(6): scratch(A.vfs('e2', 0.18 + 0.12*k), n=2, gap=0.1, g=0.08)
A.paper(A.SH['doc'][0] + 0.1)
for k in range(4): scratch(A.vfs('p1', 0.08 + 0.1*k), n=1, g=0.1)
A.riser(A.vfs('p1', 0.6), 1.0, g=0.07); A.hit(A.vfs('p1', 0.92), 0.5)
A.wind(A.SH['carver'][0], A.SH['carver'][1], g=0.1)
A.pin(A.SH['board1'][0] + 0.3); A.pin(A.SH['board2'][0] + 0.3)
A.wind(A.SH['lake'][0], A.SH['lake'][1], g=0.14)
A.stamp(A.DUR - 2.4)
A.end_hit()
A.save('mix.wav')
