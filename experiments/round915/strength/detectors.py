import numpy as np,sys
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round796/causal')
from run import run,V
from functools import lru_cache
@lru_cache(None)
def phases(tag,q):
 path=f'../../round840/source/{tag}_{q}200_.04_720_2' if tag else f'../../round860/memory/isolated_{q}200_.04_1080_2'
 a=np.load(path+'.npy')
 p=np.loadtxt(path+'.txt').reshape(len(a),2,3,10)[:,0,:,6]
 b=a.reshape(len(a),2,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 z=np.vstack([np.zeros(2),np.angle((b[:-1].conj()*b[1:]).sum(2)).cumsum(0)])
 assert abs(p[:,1]-z[:,1]).max()<1e-8
 m=[]
 for k in [1,0]:
  x,d=run(a[:,k]@V,24)
  assert d[:,:2].min()>.8
  m.append(x)
 return np.column_stack((p,z[:,0],*m))
def age(tag,q):
 a=phases('',q)
 b=phases(tag,'mw' if q=='m' else 'ww')
 def calibrate(x,y):
  m=np.isfinite(x)
  return CubicSpline(x[m],np.where(m)[0],extrapolate=False)(y)
 return np.array([calibrate(x,y) for x,y in zip(a.T,b.T)])
out={}
for amp,tag in [('1','full'),('.75','three'),('.5','half')]:
 y=(age(tag,'m')-age(tag,'l'))*1e6
 assert np.isfinite(y[:,280:]).all()
 out[amp]=y
np.savez('observed.npz',**out)
