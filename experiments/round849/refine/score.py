import sys
sys.path.insert(0,'../../round841/models')
from model import *
for m in ['.48','.40']:
 f=Path(f'balanced_{m}_.02_0_240.txt')
 if not f.exists(): continue
 for lo in [40,60]:
  for center in ['primary','mass','charge']:
   def obs(p,rest):
    v,r,_=measurement(p,rest,lo,240-lo,'causal',center)
    q=np.loadtxt(p.with_suffix('.log'),usecols=4)
    return np.array([v,r,r-np.sqrt(1-(v/U)**2),q[1]/q[0]])
   a=obs(f,Path('../../round814/step/balanced_0_.02_0_240.txt'))
   b=obs(Path('../../round844/speed')/f,path('weak','0'))
   print(m,lo,center,'fine v r residual power',a,'delta',a-b,'pass',np.all(abs(a-b)[[0,2,3]]<[.0002,.0002,.002]))
