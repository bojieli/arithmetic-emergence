import sys
sys.path.insert(0,'../../round841/models')
from model import *
for clock in ['causal','hilbert']:
 for lo in [40,60]:
  rows=records(lo,240-lo,clock)
  for tag in ['weak','mixed','pure']:
   for m in ['.10','.25','.40','.48']:
    f=Path('../../round844/speed' if tag=='weak' else tag)/f'balanced_{m}_.02_0_240.txt'
    if not f.exists():continue
    a=np.loadtxt(f.with_suffix('.log'),usecols=(4,))
    v,r,w=measurement(f,path(tag,'0'),lo,240-lo,clock)
    x=(v/U)**2
    print(clock,lo,tag,m,v,r,a[1]/a[0],r-np.sqrt(1-x),*[r-laws[l][0](fit(rows,l,'anchor')[0]*x) for l in laws])
