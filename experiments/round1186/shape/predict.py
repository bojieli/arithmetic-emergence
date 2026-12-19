from projection import *
from pathlib import Path
from scipy.interpolate import PchipInterpolator
import sys
sys.path.insert(0,'../../round1108/path')
from scan import scan
t=np.arange(8001);tau=t/g;labels=['rest','phasevol','phasecurv','ratevol','ratecurv','reduced']
def phase(q):
 p=-np.unwrap(np.angle(q));return p-p[0]
def field(f,key,K):
 d=np.load(Path('../../round'+f+'/compact/'+key+'-modes.npz'))['nominal']
 return d[:,5*K-5]+1j*d[:,5*K-4]
def init(K):
 q=field('1159/space' if K==1 else '1148/space','rest',K)
 p=phase(q)
 return p,PchipInterpolator(p,t,extrapolate=False)
def surrogate(K,key):
 return PchipInterpolator(t,phase(np.load(f'{K}-{key}.npy')))(tau)
def estimate_rates(K,code,p):
 r,F=init(K);a=F(p)
 assert np.isfinite(a).all()
 slope=lambda y:(t[2000:]-5000)@y[2000:]
 u=scan(a,tau,1000)
 return dict(K=K,code=code,matched=1e6*(slope(p)/slope(np.interp(tau,t,r))-1),whole=1e6*((a[-1]-a[2000])/(tau[-1]-tau[2000])-1),peak=u['worst'],i=u['i'],j=u['j'],n=u['n'],bad=u['bad'])
if __name__=='__main__':
 rows=[]
 for K in [1,2]:
  for code in labels:
   r=estimate_rates(K,code,surrogate(K,code));print(r);rows.append(r)
 write('forecast',rows)
