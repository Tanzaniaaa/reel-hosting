import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from audio import *
A = Reel('timeline.json', 'lines.txt', 'vo')
def shutter(x, g=0.35):
    # 1890s camera shutter: two short high clicks (sound from frame 1)
    nz = A.noise(); hp = A.hp(nz, 2500)
    for dx in (0.0, 0.07):
        t = A.t - (x + dx); m = (t >= 0) & (t < 0.025)
        A.sfx += np.where(m, hp*np.exp(-np.clip(t, 0, 1)*180), 0)*g
A.music_track()
A.cut_whooshes(g=0.05)
A.wind(0.0, A.SH['flight'][1], g=0.22)               # Arctic wind from frame 1
shutter(0.08)
A.typewriter(3.0)                                    # case card
A.wind(A.SH['crash'][0], A.SH['march'][1], g=0.2)
A.paper(A.SH['photos'][0] + 0.1)
for k in range(3): shutter(A.vfs('e2', 0.05 + 0.28*k), g=0.2)
A.footsteps(A.SH['march'][0], A.SH['march'][1], per=0.55, g=0.25)
A.riser(A.vfs('r1', 0.7), 1.2, g=0.08); A.hit(A.vfs('r1', 1.0), 0.6)
for s in ('island', 'found'): A.typewriter(A.SH[s][0] + 0.2, n=6, g=0.09)
A.wind(A.SH['island'][0], A.SH['found'][1], g=0.18)
A.paper(A.SH['diary'][0] + 0.1)
A.pin(A.SH['board1'][0] + 0.3); A.pin(A.SH['board2'][0] + 0.3)
A.wind(A.SH['camp'][0], A.SH['camp'][1], g=0.16)
A.wind(A.SH['end'][0], A.DUR, g=0.14)
A.stamp(A.DUR - 2.4)
A.end_hit()
A.save('mix.wav')
