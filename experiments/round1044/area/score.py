import sys,numpy as np
sys.path.insert(0,'../../round1031/tangent')
from calibrate import record,rest
def measure(q,w):
 errs=[]
 for sign in [1,-1]:
  d=np.load(f'{q}_{w}_{sign}.npz')
  a=rest(q) if q!='414' else np.load('../../round1036/extent/200iso.npz')['a'][:,d['cl']]
  t=np.arange(len(d['b']))
  y,H,r=record(a,d['x'][:,d['cl']],d['b'],t)
  assert np.all(np.diff(y+.046*H[:,2])>0)
  errs.append(np.column_stack([r,r+.046*H[:,2]]))
 area=.0031655*360*5/16
 assert abs(np.trapezoid(d['b'])+area)<1e-12
 a=np.array(errs)*1e6
 active=a[:,abs(t-1100)<=w/2]
 rms=lambda z:np.sqrt((z*z).mean(tuple(range(z.ndim-1))))
 scale=rms(active)/area
 print(q,w,'ppm of area',scale,'rms',rms(active),'max',abs(active).max((0,1)),'odd even',rms(np.diff(active,axis=0)/2),rms(active.mean(0)),'late',a[:,2096:2177].mean(1).ravel())
 return scale
np.set_printoptions(precision=3,suppress=True)
for q in ['l','m','p','414']:
 z=np.array([measure(q,w) for w in (360,720,1440)])
 print(q,'ratio',z[2]/z[0],'pass',np.all(np.diff(z,axis=0)<0,axis=0)&(z[2]<z[0]/2))
