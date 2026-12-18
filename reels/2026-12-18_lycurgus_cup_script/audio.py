import sys, os
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from audio import *
A = Reel('timeline.json', 'lines.txt', 'vo')
A.music_track()
A.cut_whooshes(g=0.05)
A.typewriter(2.9)                                   # case card after the hook
for s in ('flip', 'workshop', 'lab'): A.typewriter(A.SH[s][0] + 0.2, n=6, g=0.09)
flip = A.vfs('h2', 0.5)
A.riser(flip, 1.0, g=0.07); A.hit(flip + 0.05, 0.6)
A.rumble(A.SH['workshop'][0], A.SH['workshop'][1], g=0.6)
A.riser(A.vfs('r1', 0.8), 1.2, g=0.08); A.hit(A.vfs('r1', 0.82), 0.7)
A.paper(A.SH['doc'][0] + 0.1)
A.pin(A.SH['board1'][0] + 0.3); A.pin(A.SH['board2'][0] + 0.3)
A.stamp(A.DUR - 2.4)
A.end_hit()
A.save('mix.wav')
