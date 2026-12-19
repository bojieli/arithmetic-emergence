from score import read,t,slope,Path,CubicSpline,np
import sys
sys.path.insert(0,'../../round796/causal')
from run import run,V,lru_cache
@lru_cache(None)
def phase(tag,q,k,method):
 a=np.load(f'{tag}_{q}200_.04_720_2.npy')[:,k]
 assert a.shape==(721,125)
 if method=='counter':
  c=a.reshape(721,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
  p=np.r_[0,np.cumsum(np.angle((c[:-1].conj()*c[1:]).sum(1)))]
  if k:assert abs(p-read(tag,q)[:,6]).max()<1e-8
  return p
 p,d=run(a@V,24)
 assert d[:,0].min()>.8 and d[:,1].min()>.8
 return p
for method in ['counter','mass']:
 for k in [1,0]:
  for tag in ['full','three','half']:
   def age(q,iso):
    a=phase('full',iso,k,method)
    b=phase(tag,q,k,method)
    m=np.isfinite(a)
    return CubicSpline(a[m],t[m],extrapolate=False)(b)
   try:z=1e6*(age('mw','m')-age('ww','l'))
   except FileNotFoundError:continue
   assert np.isfinite(z[280:]).all()
   print(method,k,tag,'M-W ppm early late later',*[slope(z,i,j) for i,j in [(280,380),(480,720),(540,720)]],flush=True)
