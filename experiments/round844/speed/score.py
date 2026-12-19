import sys
sys.path.insert(0,'../../round841/models')
from model import *
for lo in [40,60]:
 for m in ['.10','.25','.40','.48']:
  f=Path(f'balanced_{m}_.02_0_240.txt')
  if not f.exists():continue
  rest=path('weak','0')
  a=np.loadtxt(f.with_suffix('.log'),usecols=(4,))
  v,r,w=measurement(f,rest,lo,240-lo,'hilbert')
  e=r-np.sqrt(1-(v/U)**2)
  print(lo,m,'v ratio error retention pass',v,r,e,a[1]/a[0],abs(e)<.003)
  for clock in ['causal','hilbert']:
   for center in ['primary','mass','charge']:
    v,r,w=measurement(f,rest,lo,240-lo,clock,center)
    print(clock,center,v,r,r-np.sqrt(1-(v/U)**2))
