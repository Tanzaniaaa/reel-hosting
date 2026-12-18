import sys, os
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from captions import make_captions
make_captions(case=('057', 'THE LYCURGUS CUP', 'LATE ROMAN GLASS · c. 300 AD'),
  labels=[('c1', 'c1', 'OFFICIAL FINDING'), ('r1', 'p1', 'CONFIRMED'), ('t1', 't2', 'THEORY')],
  places=[('flip', 'BRITISH MUSEUM · LONDON'), ('workshop', 'ROME OR ALEXANDRIA · c. 300 AD'), ('lab', 'MICROSCOPE STUDY · 1990')],
  highlight={'green', 'red', '1990', 'gold', 'silver', 'accident', 'skill', 'colour', 'colours'},
  merges=[(('sixteenhundredyearold',), '1,600-YEAR-OLD')],
  hook='1,600 YEARS OLD.\\NIT CHANGES COLOUR.', ask='ACCIDENT or SKILL?', end_stamp='CASE OPEN', look='case')
