import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from audio import *
A = Reel('timeline.json', 'lines.txt', 'vo')
def boom(x, g=0.5, dist=1.0):
    """distant cannon-like boom: low muffled thud + long rolling tail (the Barisal guns, heard 'about ten miles off')"""
    nz = A.lp(A.noise(), 160 if dist > 0.5 else 260)
    t = A.t - x; m = t >= 0
    env = np.where(m, (1 - np.exp(-np.clip(t, 0, 9)*60))*np.exp(-np.clip(t, 0, 9)*2.2), 0)
    thump = np.where(m, np.sin(2*np.pi*38*t)*np.exp(-np.clip(t, 0, 9)*5), 0)
    A.sfx += (nz*env*9.0 + thump*1.0)*g
def surf(a, b, g=0.12):
    A.sfx += A.lp(A.noise(), 500)*A.win(a, b, 0.6)*(0.6 + 0.4*np.sin(2*np.pi*A.t/7.0))**2*g
A.music_track()
A.cut_whooshes(g=0.05)
surf(0.0, A.SH['open'][1] + 0.5)
boom(0.12, g=0.8)                                  # sound from frame 1
A.typewriter(3.0)                                    # case card
boom(A.vfs('h1', 0.75), g=0.35)
A.wind(A.SH['delta'][0], A.SH['delta'][1], g=0.12)
A.typewriter(A.SH['delta'][0] + 0.2, n=6, g=0.09)
surf(A.SH['jetty'][0], A.SH['jetty'][1], g=0.12)
A.typewriter(A.SH['jetty'][0] + 0.2, n=6, g=0.09)
surf(A.SH['river'][0], A.SH['river'][1], g=0.06)
boom(A.vfs('e2', 0.95), g=0.3)
A.riser(A.vfs('r1', 0.8), 1.2, g=0.08); A.hit(A.vfs('r1', 1.0), 0.5)
A.paper(A.SH['letter'][0] + 0.1)
boom(A.vfs('p1', 1.0) + 0.15, g=0.4)
A.paper(A.SH['mapc'][0] + 0.1)
surf(A.SH['verandah'][0], A.SH['verandah'][1], g=0.1)
A.typewriter(A.SH['verandah'][0] + 0.2, n=6, g=0.09)
A.paper(A.SH['world'][0] + 0.1)
A.pin(A.SH['board1'][0] + 0.3); A.pin(A.SH['board2'][0] + 0.3)
surf(A.SH['end'][0], A.DUR, g=0.1)
boom(A.SH['end'][0] + 0.3, g=0.4)
A.stamp(A.DUR - 2.4)
A.end_hit()
A.save('mix.wav')
