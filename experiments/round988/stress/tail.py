import numpy as np,sys
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
from pathlib import Path
sys.path.insert(0,'../../round983/energy')
from sumrule import launchenergy,wgt
def tail(tag,T,R=300,shell=None):
 q=np.load(shell or f'../../round983/energy/charge{tag}_0.5_0.04.npz')['q'][:,(R-150)//50]
 v=np.arange(len(q))*.2-R
 g=CubicSpline(v,q)(v,1)
 A=1/(T-v)
 # integrate q'^2 - (1-w/r)^2 (q'+q/r)^2 against dr/(2r)
 c0=-2*g*q*A-q*q*A**2/2
 c1=2*(g*g*A+g*q*A**2+q*q*A**3/3)
 c2=-(g*g*A**2/2+2*g*q*A**3/3+q*q*A**4/4)
 def cum(x):
  from scipy.integrate import cumulative_simpson
  return cumulative_simpson(x,x=v,initial=0)
 s=.5*(cum(c0-v*c1+v*v*c2)+v*cum(c1-2*v*c2)+v*v*cum(c2))
 return np.array([[simpson(x*wgt(v,W),x=v) for W in (150,300,450,600)] for x in (s,cum(g*g))])
if __name__=='__main__':
 for tag in ['weak','mixed','pure']:
  for path in sorted(Path('.').glob(tag+'*.npy')):
   a=np.load(path);en=launchenergy(tag,.2)
   print(path)
   for T in [1000,1200,1600]:
    i,e,s,m,d,b=simpson(np.concatenate([np.zeros((1,4,6)),a[:round(T/.4)]]),dx=.4,axis=0).T
    extra,loss=tail(tag,T)
    print(T,'tail',np.round(extra,7),'closure ppm',np.round((s+extra+i-en)*1e6/en,3))
    if T==1600:print('Smean Sother loss residual ppm',np.round(np.c_[m+extra,s-m,loss,(s+extra-loss)*1e6/en],7))
