from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import CubicSpline,RectBivariateSpline
from scipy.signal import savgol_filter
from functools import lru_cache
sys.path.insert(0,'../../round937/accelerations')
from calc import run,c,charge
root=Path('../../round902/roundtrip')
t=np.arange(1081)
def phase(a):return np.r_[0,np.cumsum(np.angle((a[:-1].conj()*a[1:]).sum(1)))]
def mode(a):return a.reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
def local(z,r,tau,x,der=0):return RectBivariateSpline(t,r,z).ev(tau,x,dy=der)
@lru_cache(None)
def point(D,tag):
 u,ages,x,v,h=run(D,tag)
 return CubicSpline(u,x[0])(t),CubicSpline(u,v[0])(t),CubicSpline(u,v[0])(t,1)
def estimate(D,tag,h=1.,dt=.125,scaled=True,cal=True):
 f=root/f'uniform_{tag[0]}w{D}_.04_1080_2'
 rec=np.loadtxt(str(f)+'.txt').reshape(-1,2,3,10)[:,0,1]
 z=np.load(str(f)+'.npy')
 fix,mov=mode(z[:,0]),mode(z[:,1])
 assert max(abs(phase(mov)-rec[:,6]))<1e-8
 x=rec[:,3]/c
 X,V,A=point(D,tag)
 raw=np.load(f'{tag}_{h}_{dt}.npz')
 a=raw['a'];tau=CubicSpline(phase(a),t)(rec[:,6]) if cal else t
 om=CubicSpline(t,phase(a))(tau,1)
 d=D/c
 Q=charge('weak',d)
 b=-Q(t-d)/d
 bx=-(Q(t-d,1)+Q(t-d)/d)/d
 scale=1+b if scaled else np.ones_like(t)
 arg=np.maximum(x,1.e-5)*scale
 r=np.arange(raw['phase'].shape[1])*h
 corr=local(raw['phase'],r,tau,arg)
 ov=np.angle((mov.conj()*fix).sum(1))
 v=(ov-corr)/(om*arg)
 lr=np.log(np.linalg.norm(fix,axis=1)/np.linalg.norm(mov,axis=1))
 la=np.log(raw['amp'])
 shift=(lr-local(la,r,tau,arg)+local(la,r,tau,0*t))/local(la,r,tau,arg,1)/scale
 dm=rec[:,9]*c
 neutral=raw['neutral']
 pred=-scale**2*local(neutral,r,tau,arg,1)
 delta=(dm-bx-pred)/(-scale**3*local(neutral,r,tau,arg,2))
 md=z[:,0].mean(1)-z[:,1].mean(1)
 dif=(md+bx*x-(local(neutral,r,tau,arg)-local(neutral,r,tau,0*t))*scale)/(scale**2*local(neutral,r,tau,arg,1))
 return dict(x=x,X=X,V=V,v=v,unc=ov/(om*arg),amp=x+shift,neutral=x+delta,md=x+dif,tau=tau,om=om,ov=ov,corr=corr,b=b,bx=bx,A=A)
def rate(y,u):return np.polyfit(u,np.cumsum(y)[u]-.5*y[u],1)[0]
if __name__=='__main__':
 for D in [200,240,300]:
  a,b=[estimate(D,k) for k in ['weak','mixed']]
  print(D,'time, X x amp neutral md V v unc M then W')
  for j in [720,850,900,950,1000,1050,1072]:
   for q in [b,a]:print(j,*np.round([q[k][j] for k in 'X x amp neutral md V v unc'.split()],6))
  for u in [np.arange(720,901),np.arange(900,1073)]:
   print('window',D,u[0],'mean M−W velocity from point, k2 phase, uncorrected phase, intensity slope, other slopes')
   for k in 'V v unc x amp neutral md'.split():
    diff=b[k]-a[k]
    if k in ['V','v','unc']:
     print(k,np.polyfit(u,diff[u],1)[0],diff[u].mean(),rate(.5e6*(b[k]**2-a[k]**2),u))
    else: print(k,np.polyfit(u,diff[u],1)[0],diff[u].mean())
