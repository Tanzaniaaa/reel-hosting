import sys, os
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from captions import make_captions
make_captions(case=('062', 'THE BARISAL GUNS', 'BENGAL DELTA · c.1870-1950'),
  labels=[('h1', 'e1', 'CONFIRMED'), ('e2', 'p3', 'WITNESS CLAIM'), ('p4', 'p4', 'CONFIRMED'), ('t1', 't1', 'THEORY'), ('t2', 't2', 'THEORY'), ('f1', 'f1', 'OPEN QUESTION')],
  places=[('delta', 'BARISAL, BENGAL · 1870s'), ('jetty', 'BAY OF BENGAL COAST'), ('verandah', 'BARISAL · EARLY 1950s')],
  highlight={'eighty', '80', 'cannon', 'gun', 'barisal', 'guns', 'ships', 'none', 'silent', 'stranger', 'never', 'near', 'distant', 'south', 'sea', 'fifties', 'belgium', 'finger', 'waves', 'earth', 'quakes', 'proven'},
  merges=[(('eighty',), '80'), (('nineteen', 'fifties'), '1950s')],
  hook='80 YEARS OF CANNON FIRE.\\NNOBODY FOUND A GUN.', ask='SEA or EARTH?', end_stamp='UNSOLVED', look='case')
