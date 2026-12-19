import numpy as np
from scipy.optimize import brentq
from pathlib import Path
m=.3594356706798569
res=[]
for line in Path('scores.txt').read_text().splitlines():
 if not line[0].isdigit():continue
 R,k,d,u,y,*_=map(float,line.split())
 tB=2*m*(R/4.63519)**2/.108513
 def wave(a):
  z=1-a*a;w=1+(d-1)*a*a
  return m*a/np.sqrt(z)+(7*a*z**(-4.5)*w**4+8*a*(d-1)*z**(-3.5)*w**3)/tB-k
 grid=np.linspace(0,.8,1601)
 idx=np.flatnonzero(np.signbit(wave(grid[:-1]))!=np.signbit(wave(grid[1:])))
 v=brentq(wave,grid[idx[0]],grid[idx[0]+1]) if len(idx) else np.nan
 free=k/np.hypot(k,m)
 res.append([R,d,k,u,free,v,y,m/np.hypot(k,m)])
 print(*np.round(res[-1],7))
a=np.array(res)
for R in sorted(set(a[:,0])):
 for d in [-1,0,1,2,3,99]:
  b=a[(a[:,0]==R)&((a[:,1]==d)|(d==99))]
  if len(b):print('R,d,missing,median speed free vs bound, phase vs fixed k',R,d,sum(np.isnan(b[:,5])),*np.nanmedian(abs(b[:,3:4]-b[:,4:6]),axis=0),np.median(abs(b[:,6]-b[:,7])))
