import sys, os
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from captions import make_captions
make_captions(case=('059', 'THE BLOOP', 'SOUTH PACIFIC OCEAN · 1997'),
  labels=[('p1', 'p1', 'WITNESS CLAIM'), ('p2', 'p2', 'THEORY'), ('t1', 't1', 'OFFICIAL FINDING'), ('t2', 't2', 'THEORY')],
  places=[('map', 'SOUTH PACIFIC · 50 S 100 W'), ('listen', 'NOAA HYDROPHONES · 1997'), ('sea', 'SOUTH PACIFIC · 1997'), ('ice', 'ANTARCTICA')],
  highlight={'bloop', '1997', 'ice', 'animal', 'alive', 'squid', 'noaa', 'whale', 'iceberg'},
  merges=[(('five', 'thousand'), '5,000'), (('sixteen', 'hundred'), '1,600')],
  hook='HEARD 5,000+ KM AWAY.\\NWHAT MADE IT?', ask='ICE or ANIMAL?', end_stamp='CASE OPEN', look='case')
