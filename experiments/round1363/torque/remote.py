from pathlib import Path
import numpy as np, json,hashlib,re
from measure import velocity
def lookup(k):
 return np.fromstring(re.search(k+r'\[125\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',',dtype=int)
edges=[lookup(k) for k in ['nx','px','ny','py']]
def L(y):
 z=-4*y
 for edge in edges:z+=y[:,edge]
 return z
def ft(x):return np.fft.rfft(x.reshape(-1,25,5),axis=-1)[:,:,1:]/5
def pair(x,y):return ((x*np.conj(y)).imag*[1.,2.]).sum(axis=(1,2))/25
def rms(z):return float(np.sqrt(np.mean(z*z)))
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
 s,h,d,k,_,seed=map(float,Path(name).stem.split('_'))
 rows=[]
 for i in [0,3]:
  b=a[:,i,9:384].reshape(-1,3,125)-1
  u=b[:,1]*10
  x=ft(u)
  y=L(u);w=L(u*u)
  linear=pair(x,ft(y/8))
  assert abs(linear).max()<1e-13
  c=pair(x,ft((2*u*y+w)/160))
  q=pair(x,ft(u*w/1600))
  f=pair(x,ft(.95*((10-h)*b[:,0]+(10+h)*b[:,2]-2*u)/h**2))
  deriv=velocity(pair(x[8:-8],velocity(x)))
  source=c+q
  total=source+f
  err=rms(deriv-total[16:-16])/rms(total[16:-16])
  for j in range(10):
   t=slice(3000*j,3000*(j+1))
   rows.append(dict(h=h,dt=d,seed=int(seed),eps=[0,.006][i//3],end=(j+1)*1500,error=err,second=rms(abs(x[t,:,1])),cubic=rms(c[t]),quartic=rms(q[t]),internal=rms(source[t]),radial=rms(f[t]),globaldrift=rms(a[t,i,4]/a[0,i,4]-1)))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
