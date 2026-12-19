from pathlib import Path
import sys,numpy as np
sys.path.insert(0,'../../round1169/observer')
import test
from scipy.interpolate import PchipInterpolator
from scan import scan
from fit import fit,four
source=Path('../../round1169/observer/test.py').read_text()
s=source[source.index('def steer'):source.index('def sample')].replace('speeds,E,origin,h,cubic','speeds,E,origin,h,cubic,start,D,dv').replace('range(2,','range(start,').replace('  e=0','  if i==D:v+=dv\n  e=0')
exec(s)
def measure(tags,h,v,D,wait):
 t=test.t;o=h*np.floor(v*t/h+.5)
 raw=[np.load(test.base/(tag+'.npz')) for tag in tags]
 Q=[u['q'] for u in raw]
 E=np.mean([np.load('../../round1169/observer/'+tag+'.npz')['e'] for tag in tags],axis=0)
 first=[four(q,h,o) for q in Q]
 initial=np.mean(first,axis=0)
 x=np.zeros(D+1) if wait else np.maximum(np.arange(D+1)-2,0)*initial[0]
 if D:
  info=[fit(q,h,o,x,D) for q in Q]
  est,sen,n,err=np.mean(info,axis=0)
 else:est,sen=initial;n=4;err=0
 p=steer(est if wait else initial[0],E,o,h,True,D if wait else 2,D,0 if wait else est-initial[0])
 assert np.max(abs(x-p[:D+1]))<1e-8
 assert max(abs(p-o))+2*h<80 and max(abs(np.diff(p)))<.651 and max(abs(p[14:]-p[:-14]))+4*h<14 and max(abs(p[480:]-p[:-480]))+160+2*h<480
 U=np.r_[0,np.sqrt(1-np.diff(p[:-14])**2).cumsum()]
 P=[]
 for q in Q:
  a=test.sample(q,36+(p-o)/h)[:-14];z=-np.unwrap(np.angle(a));z-=z[0]
  assert min(abs(a[2000:]))/abs(a[0])>.05 and min(np.diff(z))>0 and max(np.diff(z))<np.pi
  P.append(z)
 return U,P,(est,sen,int(n),err)
def run(v,h,rest,moving):
 for D,wait in [(0,False)]+[(d,w) for d in [2,4,8,16,32] for w in [False,True] if d!=2 or w]:
  try:
   S,a,_=measure(rest,h,0,D,wait)
   U,b,params=measure(moving,h,v,D,wait)
   L,W=[PchipInterpolator(p,S,extrapolate=False)(q) for p,q in zip(a,b)]
   assert np.isfinite(W).all() and np.isfinite(L).all()
   print(v,h,D,int(wait),*params,*[scan(r,U,1000)['worst'] for r in [L,W,W-L+U]],flush=True)
  except AssertionError as e:
   import traceback
   print(v,h,D,int(wait),'unusable',traceback.extract_tb(e.__traceback__)[-1],flush=True)
if __name__=='__main__':
 run(.5,.5,['1141-rest','1147-rest'],['1141-axial','1147-wide'])
 run(.3,.5,['1141-rest','1147-rest'],['1137-axial','1138-axial'])
 run(.5,2/3,['1159-rest','1148-rest'],['1159b-wide','1148-wide'])
 run(.3,2/3,['1159-rest','1148-rest'],['1159-axial','1148-axial'])
