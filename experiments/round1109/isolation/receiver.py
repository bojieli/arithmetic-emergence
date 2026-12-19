from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from functools import lru_cache
R=Path('../../round1103/moving/compact')
S=Path('../../round1107/strain/compact')
local=Path('compact')
cases={'primary':(R/'rest',R/'moving',R/'match'),'symmetric':(R/'symr',R/'symm',S/'amp2'),'wider':(R/'wider',R/'widem',R/'widematch'),'isolated':(local/'rest',local/'native',local/'matched')}
t=np.arange(8001)
s=np.sqrt(.96)
tau=t*s
J0=.009208151015845567**2*np.exp(-1/49)
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
@lru_cache(None)
def wave(p):
 a=dict(np.load(str(p)+'.npz'))
 X=a['nominal'];q=X[:,0]+1j*X[:,1]
 u=-np.unwrap(np.angle(q));u-=u[0]
 assert np.all(np.diff(u)>0)
 a['q']=q;a['phase']=u;a['mean']=X[:,4]
 a['J']=-4*np.imag(q.conj()*(X[:,2]+1j*X[:,3]))/m/J0
 return a
def fit(a,i=2000,j=8000):return np.polyfit(t[i:j+1],a[i:j+1],1)[0]
def inverse(a,b):
 age=PchipInterpolator(a,t,extrapolate=False)(b)
 assert np.isfinite(age).all()
 return age
def windows(age,minimum=1000):
 step=int(np.ceil(minimum/s))
 low=high=tot=0
 worst=(-1.,)
 for i in range(2000,8001-step):
  e=1e6*((age[i+step:]-age[i])/(tau[i+step:]-tau[i])-1)
  low+=np.count_nonzero(e< -500)
  high+=np.count_nonzero(e>500)
  tot+=len(e)
  j=abs(e).argmax()
  worst=max(worst,(abs(float(e[j])),i,i+step+j,float(e[j])))
 return (*worst,low,high,tot,(low+high)/tot)
def comparison(a,b):
 x,y=wave(a),wave(b)
 r=x['phase'];z=y['phase']
 print(a,b,'nominal, halves and age ppm',*[1e6*(fit(z,i,j)/fit(r,i,j)/s-1) for i,j in [(2000,8000),(2000,5000),(5000,8000)]],1e6*(fit(z)/fit(np.interp(tau,t,r))-1))
 print('relative min amplitude',min(min(abs(u['q'][2000:]))/abs(u['q'][0]) for u in [x,y]))
 for u in [x,y]:
  print('E0, E100/E0, J/J0 late median, passes',u['total'],np.median(u['energies'][60:,1])/u['total'],np.median(u['J'][6000::100]),np.sum(u['J'][6000::100]>.1))
 age=inverse(r,z)
 print('inverse full ppm',1e6*((age[-1]-age[2000])/(tau[-1]-tau[2000])-1))
 for k in (1000,3000):
  print('inverse minimum,worst abs,start,end,signed,low,high,total,fail fraction',k,*windows(age,k))
if __name__=='__main__':
 ready={k:v for k,v in cases.items() if all(p.with_suffix('.npz').exists() for p in v)}
 for k,(a,b,c) in ready.items():
  print(k)
  comparison(a,b);comparison(a,c)
 if (local/'axial.npz').exists():comparison(local/'fullrest',local/'axial')
 for tag in [1,2]:
  print('mixed boxes tag',tag, 'moving',*ready)
  for key,refs in ready.items():
   print('rest',key,*[round(windows(inverse(wave(refs[0])['phase'],wave(other[tag])['phase']))[0],2) for other in ready.values()])
