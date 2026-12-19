from correction import *
from itertools import combinations
def rms(a):return np.sqrt(np.mean(a*a))
for tag in (0,1,2):
 for i,j in combinations(range(1,4),2):
  a,b=(wave(cases[list(cases)[k-1]][tag]) for k in (i,j))
  x=a['mean']-b['mean'];y=delta(i,tag)-delta(j,tag)
  w=a['phase']-b['phase'];z=scalar(i,tag)-scalar(j,tag)
  sel=slice(2000,None)
  print(tag,i,j,'scalar corr and residual ratio',np.corrcoef(x[sel],y[sel])[0,1],rms((x-y)[sel])/rms(x[sel]),'phase corr and residual ratio',np.corrcoef(w[sel],z[sel])[0,1],rms((w-z)[sel])/rms(w[sel]))
