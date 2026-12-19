from pathlib import Path
from math import log,sqrt,pi
src=Path('../../round125/dilute/radial.py').read_text().split(' return dict(radial=')[0]
exec(src+' return r,a,b,mu,K,K+H+V-Q\n')
with open('profiles.txt','w') as f:
 for N in [1,.5]:
  r,a,b,mu,K,E=solve(N,5,.005)
  r=[x for x in r if x<2000]
  print(N,len(r),mu,K,E,file=f)
  for x,y,z in zip(r,a,b):print(x,y,z,file=f)
