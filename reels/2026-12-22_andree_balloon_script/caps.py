import sys, os
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from captions import make_captions
make_captions(case=('061', 'THE ANDREE BALLOON', 'SVALBARD, ARCTIC · JULY 1897'),
  labels=[('h1', 'e2', 'CONFIRMED'), ('p1', 'p3', 'CONFIRMED'), ('t1', 't1', 'THEORY'), ('t2', 't2', 'THEORY'), ('f1', 'f1', 'OPEN QUESTION')],
  places=[('flight', 'DANES ISLAND, SVALBARD · 11 JULY 1897'), ('crash', 'PACK ICE · 14 JULY 1897'), ('island', 'KVITOYA (WHITE ISLAND) · OCT 1897'), ('found', 'KVITOYA · 6 AUGUST 1930')],
  highlight={'film', 'thirtythree', '33', 'balloon', 'sixtyfive', '65', 'pole', 'ending', 'island', 'diaries', 'writing', 'stops', 'cold', 'meat', 'parasite', 'developed', 'three'},
  merges=[(('thirtythree',), '33'), (('sixtyfive',), '65')],
  hook='33 YEARS IN ARCTIC ICE.\\NSOME OF THE FILM SURVIVED.', ask='COLD or BEAR MEAT?', end_stamp='UNSOLVED', look='case')
