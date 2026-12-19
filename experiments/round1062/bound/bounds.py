from pathlib import Path
import sys,numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round1031/tangent')
from calibrate import record
from scipy.integrate import quad
def upper(d,e):
 def poly(x):return x**3*(10-15*x+6*x*x)
 def f(x):return 2*np.sinh(e*x/2)**2
 assert (1+e)*np.sqrt(880**2-(880-660-d/2)**2)<880
 return 1e6*(d*quad(lambda x:2*f(poly(x))+f(1-2*poly(x)),0,1,epsabs=1e-15)[0]+2*(210-d)*f(1))
def analyze(q,root,e):
 tag='high' if e==.008 else 'low'
 a=Path(root)/f'{tag}_{q}200_.04_960_2'
 b=Path('../../round'+('863/third' if q=='p' else '860/memory'))/f'isolated_{q}200_.04_1080_2'
 P,R=[np.loadtxt(str(k)+'.txt').reshape(-1,2,3,10)[:,0,:,6] for k in [a,b]]
 t=np.arange(len(P))
 h=np.column_stack([CubicSpline(v,np.arange(len(v)),extrapolate=False)(u)-t for u,v in zip(P.T,R.T)])
 x,z=[np.load(str(k)+'.npy')[:,1] for k in [a,b]]
 y,H,r=record(z,x,np.zeros(len(x)),t)
 U=np.c_[h,r,r+.046*H[:,2]]
 assert np.isfinite(U).all()
 return U[880:]*1e6
for d,root in [(120,'../../round947/reunion'),(200,'.')]:
 for e in ([.008,.004] if d==120 else [.008]):
  limit=upper(d,e)
  print('width, strength, limit',d,e,limit,'R28/36/42 projection fixed')
  for q in 'lmp':
   try:X=analyze(q,root,e)
   except FileNotFoundError:continue
   print(q,'excess mean',(X.mean(0)-limit).round(3),'fraction %',((X.mean(0)/limit-1)*100).round(4),'n above',(X>limit).sum(0))
