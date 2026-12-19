import sys, os
sys.path.insert(0, os.path.join(os.environ['FACTORY'], 'lib'))
from captions import make_captions
make_captions(case=('058', 'THE CHRISTIE DISAPPEARANCE', 'SURREY TO HARROGATE · DEC 1926'),
  labels=[('h2', 'c1', 'OFFICIAL FINDING'), ('p1', 'p3', 'CONFIRMED'), ('t1', 't2', 'THEORY')],
  places=[('slope', 'NEWLANDS CORNER, SURREY · 4 DEC 1926'), ('hotel', 'HARROGATE, YORKSHIRE'), ('register', 'SWAN HYDRO · DEC 1926')],
  highlight={'eleven', 'headlights', 'christie', 'thousands', 'harrogate', 'neele', 'lover', 'memory', 'forget', 'plan', 'strangest'},
  hook='11 DAYS MISSING.\\NNEVER FULLY EXPLAINED.', ask='FORGOT or PLANNED?', end_stamp='CASE OPEN', look='case')
