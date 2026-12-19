import sys
import numpy as np
from scipy.interpolate import CubicSpline,RectBivariateSpline
sys.path.insert(0,'../../round943/center')
from estimate import phase,mode,c
def check(tag,law,e,late=False):
 root='970/coast' if late else '945/impulse'
 f=f'../../round{root}/{law}_{tag[0] if tag!="weak" else "l"}200_.04_{1080 if late else 720}_2'
 rec=np.loadtxt(f+'.txt').reshape(-1,2,3,10)[:,0,1]
 a=np.load(f+'.npy')
 z,w=mode(a[:,0]),mode(a[:,1])
 raw=np.load(f'{tag}_0.5_0.02.npz')
 q=raw['a']
 t=np.arange(1081)
 u=np.arange(900,1073) if late else np.arange(480,681)
 x=rec[u,3]/c
 assert np.min(x)>.1
 iso='863/third' if tag=='pure' else '860/memory'
 ref=np.loadtxt(f'../../round{iso}/isolated_{tag[0] if tag!="weak" else "l"}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
 tau=CubicSpline(ref,t)(phase(w)[u])
 if '--radial' in sys.argv:tau=CubicSpline(phase(q),t)(phase(w)[u])
 om=CubicSpline(t,phase(q))(tau,1)
 obs=np.angle((w[u].conj()*z[u]).sum(1))
 expected=RectBivariateSpline(t,np.arange(raw['phase'].shape[1])*.5,raw['phase']).ev(tau,x)
 v=(obs-expected)/(om*x)
 age=np.polyfit(u,tau-u,1)[0]
 print(tag,law,'uncorrected corrected mean,median,std ratios',np.round([(obs/(om*x)).mean()/e,v.mean()/e,np.median(v)/e,v.std()/e],7),'age ppm, residual',age*1e6,(age+1-np.sqrt(1-v.mean()**2))*1e6)
 return v.mean()/e
for late in [False,True]:
 for law,e in [('low',.004),('high',.008)]:
  if late and law=='low':continue
  try:d=[check(tag,law,e,late) for tag in ['weak','mixed','pure']]
  except FileNotFoundError as ex:print(ex);continue
  print(late,law,'spread',np.ptp(d))
