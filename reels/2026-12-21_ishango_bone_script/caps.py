import sys, os
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from captions import make_captions
make_captions(case=('060', 'THE ISHANGO BONE', 'LAKE EDWARD, CONGO · c. 20,000 YEARS AGO'),
  labels=[('h1', 'h1', 'OFFICIAL FINDING'), ('e2', 'e3', 'CONFIRMED'), ('p1', 'p2', 'DISPUTED'), ('t1', 't1', 'THEORY'), ('t2', 't2', 'THEORY')],
  places=[('map', 'ISHANGO · LAKE EDWARD · 1950'), ('dig', 'ISHANGO, BELGIAN CONGO · 1950'), ('carver', 'LAKE EDWARD · c. 20,000 YEARS AGO'), ('lake', 'LAKE EDWARD · DR CONGO')],
  highlight={'bone', '168', '20,000', 'quartz', 'sixty', 'prime', 'calendar', 'maths', 'ishango', 'counting', 'eleven', 'thirteen', 'seventeen', 'nineteen', 'stranger'},
  merges=[(('twenty', 'thousand'), '20,000'), (('one', 'hundred', 'and', 'sixtyeight'), '168'), (('sixmonth',), 'SIX-MONTH')],
  hook='168 NOTCHES.\\N20,000 YEARS OLD.', ask='CALENDAR or MATHS?', end_stamp='CASE OPEN', look='case')
