import sys, os
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from audio import *
A = Reel('timeline.json', 'lines.txt', 'vo')
A.music_track()
A.cut_whooshes(g=0.05)
A.typewriter(2.9)                                   # case card after the hook
for s in ('slope', 'hotel', 'register'): A.typewriter(A.SH[s][0] + 0.2, n=6, g=0.09)
A.wind(0, A.SH['doc'][0], g=0.2)
A.wind(A.SH['search'][0], A.SH['map'][0], g=0.22)
A.footsteps(A.SH['search'][0] + 0.3, A.SH['map'][0] - 0.2, per=0.45, g=0.25)
A.paper(A.SH['doc'][0] + 0.1); A.paper(A.SH['map'][0] + 0.1); A.paper(A.SH['register'][0] + 0.1)
A.riser(A.vfs('c1', 0.85), 1.0, g=0.07); A.hit(A.vfs('c1', 0.86), 0.6)   # the name on the licence
A.riser(A.vfs('p2', 0.55), 1.2, g=0.08); A.hit(A.vfs('p2', 0.57), 0.7)   # "the surname of her husband's lover"
A.wind(A.SH['hotel'][0], A.SH['guest'][1], g=0.15)
A.pin(A.SH['board1'][0] + 0.3); A.pin(A.SH['board2'][0] + 0.3)
A.stamp(A.DUR - 2.4)
A.end_hit()
A.save('mix.wav')
