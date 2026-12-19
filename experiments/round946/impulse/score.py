from pathlib import Path
import sys,csv,numpy as np
sys.path.insert(0,'../../round943/center')
from demod import demod
def rows(p):
 tag,h,dt,T=p.stem.split('_')
 z=np.load(p);ph=z['phase']
 for j,(x,edge,a,b,d) in enumerate(z['x']):
  R=[28,36,42][j//2]
  trend,v,osc=demod(x,ph)
  for lo,hi in [(480,680),(480,580),(580,680),(500,700),(900,1100),(1300,1500)]:
   if int(T)<hi:continue
   u=np.arange(lo,hi+1)
   vv,raw,m,y,k,r=np.polyfit(u,np.stack([trend,x,a,b,d,a+b+d])[:,u].T,1)[0]
   yield dict(tag=tag,h=float(h),dt=float(dt),T=int(T),R=R,it=[6,0][j%2],lo=lo,hi=hi,v=vv,raw=raw,x680=trend[680],lag=680-trend[680]/vv,speedstd=v[u].std(),rms=np.mean((trend[u]-(u-300))**2)**.5,edge=max(edge[u]),m=m,first=y,curv=k,age=r,rel=r+.5*vv**2,low_rate=16*r,high_rate=64*r,low_err=16*(r+.5*vv**2),high_err=64*(r+.5*vv**2))
if __name__=='__main__':
 a=[]
 for p in sorted(Path('.').glob('*.npz')):a.extend(rows(p))
 with open('scores.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=a[0].keys());w.writeheader();w.writerows(a)
 keys='tag h dt R it v raw x680 lag speedstd rms age high_rate high_err'.split()
 print(*keys)
 for b in a:
  if b['lo']==480 and b['hi']==680 and (b['R']==36 or b['h']==1 and b['dt']==.125) and b['it']==6:
   print(*(v if isinstance(v,str) else f'{v:.8g}' for v in [b[k] for k in keys]))
