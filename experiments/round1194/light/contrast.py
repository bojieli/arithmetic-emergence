"""Compare the same lab times and the same nominal path after removing advection."""
import numpy as np
from receiver import scan, PchipInterpolator
v=1/np.sqrt(5)
ref=np.load('readings/k1rest.npz')
def phase(z):
 inc=np.angle(z[:-1]/z[1:])
 assert inc.min()>0
 return np.r_[0.,inc.cumsum()]
def read(p):
 data=np.load(p+'/readings/k1axial.npz')
 vel=np.diff(data['direct'])
 print(p,'direct speed t0, range, sd[0:480], sd[2000:]',
      vel[0],min(vel),max(vel),np.std(vel[:480]),np.std(vel[2000:]))
 return data
a,b=map(read,['../../round1185/light','.'])
for name in ['nominal','direct','causal']:
 n=7987 if name=='causal' else 8001
 x=ref[name][:n]
 T=np.r_[0,np.cumsum(np.sqrt(1-np.diff(x)**2))]
 f=PchipInterpolator(phase(ref[name+'q'][:n]),T,extrapolate=False)
 def residual(data):
  dx=np.diff(data[name][:n])
  t=np.r_[0,np.cumsum(np.sqrt(1-dx**2))]
  return f(phase(data[name+'q'][:n]))-t
 try:
  z=residual(b)-residual(a)
 except AssertionError:continue
 if not np.isfinite(z[2000:]).all():continue
 t=np.arange(n)*np.sqrt(.8)
 for gap in [1000,3000]:print(name,'difference of residual ages per nominal proper time',gap,scan(t+z,t,gap))
