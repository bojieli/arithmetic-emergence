from pathlib import Path
import numpy as np,sys
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round791/uniform')
from init import profile,c
t=np.arange(721)
def sample(tag,d,ap):
 path=Path({200:'../../round791/uniform',240:'../../round811/distance',300:'../../round836/forecast'}[d])
 x=np.loadtxt(path/f'uniform_{tag}{d}_.04_720_2.txt')
 y=x[(x[:,1]==0)&(x[:,2]==ap)]
 assert len(y)==721
 return y
def measured(d,ap):
 def clock(b,a):return CubicSpline(sample(a,d,ap)[:,6],t,extrapolate=False)(sample(b,d,ap)[:,6])
 return clock('mw','m')-clock('ww','l')
def weights(tag,h):
 r=np.arange(int(140/h)+1)*h
 u=profile(tag)[1][0][:,:,np.rint(r/.02).astype(int)]
 f=np.sum(u*np.exp(4j*np.pi*np.arange(5)/5)[None,:,None],axis=1)
 z=np.clip((96-r*c)/16,0,1)
 w=(np.abs(f)**2).sum(0)*(r*z**3*(10+z*(-15+6*z)))**2
 return w/w.sum()
def shift(x,d): 
 y=CubicSpline(t,x,extrapolate=False)(np.arange(281)+d/c)*1e6
 return y-y[0]
rms=lambda x: np.sqrt(np.mean(x*x))
def report(y,target,label):
 s=[np.polyfit(np.arange(a,b+1),y[a:b+1],1)[0] for a,b in [(0,100),(100,200),(200,280)]]
 print(f'{label:<20}',*(f'{x:8.3f}' for x in s),*(f'{x:8.1f}' for x in [y[120],y[280],rms(y-target)]))
print('method                  0-100  100-200  200-280   age120   age280      err')
for d in [200,240,300]:
 print(d)
 try:obs=shift(measured(d,36),d)
 except FileNotFoundError:obs=np.full(281,np.nan)
 report(obs,obs,'R36')
 if np.isfinite(obs).all():
  for ap in (28,42):report(shift(measured(d,ap),d),obs,f'R{ap}')
 report(np.zeros(281),obs,'point diff')
 for h in [2.,1.]:
  z=np.load(f'pilot{h}_{h/8}.npz')
  i=np.where(z['D']==d)[0][0]
  for m,q in enumerate(['scalar','all']):
   report(shift(z['R'][1,i,m]-z['R'][0,i,m],d),obs,f'{q} h={h}')
 w=weights('mixed',h)-weights('weak',h)
 report(shift(cumulative_trapezoid(z['B'][:,i]@w,t,initial=0),d),obs,'rigid')
 if d==200:
  for h in [2.,1.,.5]:
   q=np.load(f'curvesprobe{h}.npz')['R']
   Y=[shift(r,d) for r in q[1]-q[0]]
   for y,n in zip(Y,['direct','curvature','r²','±90','r<80','r<32']):
    report(y,obs,f'{n} h={h}')
   print('curvature-direct RMS',rms(Y[1]-Y[0]))
 if d==300:
  tt,p=np.loadtxt('../../round836/forecast/frozen.txt').T
  assert np.allclose(tt,np.arange(281)+d/c)
  report(p,obs,'empirical R836')
