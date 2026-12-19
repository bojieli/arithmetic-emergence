from pathlib import Path
import numpy as np, json,hashlib,re
from measure import velocity
def lookup(k):
 return np.fromstring(re.search(k+r'\[125\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',',dtype=int)
edges=[lookup(k) for k in ['nx','px','ny','py']]
M=4*np.eye(125)
for edge in edges:M[np.arange(125),edge]-=1
U=np.kron(np.eye(25),np.exp(4j*np.pi*np.arange(5)/5)[:,None]/np.sqrt(5))
eig,V=np.linalg.eigh(U.conj().T@M@U/8)
assert abs(M@U@V/8-(U@V)*eig).max()<1e-12
P=(U@V[:,:5]).conj()/np.sqrt(5)
def force(u):return -(2*u*(u@M)+(u*u)@M)/160-u*((u*u)@M)/1600
def dot(x,y):return (x.conj()*y).real.sum(axis=1)
def integrate(y,weights):
 n=len(weights)-1
 return .5*(y[:-1].reshape(-1,n).sum(axis=0)@np.array([weights[0]+weights[-1],*weights[1:-1]])+weights[0]*(y[-1]-y[0]))*n/sum(weights)
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
 s,h,d,k,pct,seed=map(float,Path(name).stem.split('_'))
 rows=[]
 for i in [0,3]:
  b=a[11984:29817,i,9:384].reshape(-1,3,125)-1
  u=b[:,1]*10
  x=u@P
  v=velocity(x)
  E=(dot(v,v)+eig[0]*dot(x[8:-8],x[8:-8]))/2
  radial=.95*((10-h)*b[:,0]+(10+h)*b[:,2]-2*u)/h**2
  n=u-2*((u@U.conj())@U.T).real
  assert abs(n@P).max()<1e-10
  direct=force(n)@P
  works=[dot(v,z[8:-8])[8:-8] for z in [radial@P,direct,force(u)@P-direct]]
  odd=2*(u.reshape(-1,25,5)@np.exp(-2j*np.pi*np.arange(5)/5))[:,:,None]*np.exp(2j*np.pi*np.arange(5)/5)/5
  flip=2*odd.real.reshape(u.shape)
  fd=force(n-flip)@P
  alt=[dot(v,z[8:-8])[8:-8] for z in [fd,force(u-flip)@P-fd]]
  err=np.linalg.norm(velocity(E)-sum(works))/np.linalg.norm(sum(works))
  ramp=np.arange(601)/600
  def calc(y,w):return integrate(y[:601]*ramp,w)+integrate(y[600:-600],w)+integrate(y[-601:]*ramp[::-1],w)
  out=dict(h=h,dt=d,pct=int(pct),seed=int(seed),eps=i*.002,rms=err)
  for key,w in [('',[7,32,12,32,7]),('_s',[1,4,1])]:
   start=integrate(E[8:609],w)/300
   end=integrate(E[-609:-8],w)/300
   values=[calc(y,w) for y in works]
   for label,original,y in zip(['direct','feedback'],values[1:],alt):
    rotated=calc(y,w)
    out[label+'_even'+key]=(original+rotated)/2
    out[label+'_alias'+key]=(original-rotated)/2
   out.update({k+key:z for k,z in zip(['start','end','radial','direct','feedback','resid'],[start,end,*values,abs(end-start-sum(values))/abs(end-start)])})
  rows.append(out)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
