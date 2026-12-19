from demod import *
from functools import lru_cache
u=np.arange(900,1073)
names={'m':'mixed','p':'pure','w':'weak'}
def kin(v):return rate(-1.e6*np.sqrt(1-v*v),u)
@lru_cache(None)
def predict(d,pair):
 a,b,x,v,g=run(d,names[pair[0]],names[pair[1]])
 return CubicSpline(a,x[0])(t),CubicSpline(a,v[0])(t)
def pairs():
 for d in [240,300]:
  for s in 'wmp':
   for r in 'mp':
    if r+s!='mw':yield d,r+s
if __name__=='__main__':
 print('D receiver/source x1072 minus W, mean, kinetic ppm')
 for d,p in pairs():
  x,v=predict(d,p)
  y,w=predict(d,'w'+p[1])
  print(d,p,*np.round([x[1072]-y[1072],(x-y)[u].mean(),kin(v)-kin(w)],7))
