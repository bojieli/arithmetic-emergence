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
from itertools import permutations
L={}
for m in range(-2,3):
 B=np.kron(np.eye(25),np.exp(2j*m*np.pi*np.arange(5)/5)[:,None]/np.sqrt(5))
 L[m]=-B.conj().T@M@B
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
 s,h,d,k,pct,seed=map(float,Path(name).stem.split('_'))
 rows=[]
 for i in [0,3]:
  u=(a[11992:29809,i,134:259]-1)*10
  v=velocity(u@P)
  z=np.fft.fft(u[8:-8].reshape(-1,25,5),axis=2)/5
  field={m:z[:,:,m] for m in range(-2,3)}
  field[3]=np.broadcast_to(field[0].mean(axis=1)[:,None],field[0].shape)
  field[4]=field[0]-field[3]
  def lap(y,m):return y@L[(m+2)%5-2].T
  def channel(indices):
   f=0
   for order in sorted(set(permutations(indices))):
    x,y,*rest=[field[m] for m in order]
    l,j,*more=[m if m<3 else 0 for m in order]
    if rest:f=f+x*lap(y*rest[0],j+more[0])/1600
    else:f=f+(2*x*lap(y,j)+lap(x*y,l+j))/160
   w=dot(v,f@V[:,:5].conj())
   ramp=np.arange(601)/600
   def quad(y):return integrate(y,[7,32,12,32,7])
   return quad(w[:601]*ramp)+quad(w[600:-600])+quad(w[-601:]*ramp[::-1])
  out=dict(h=h,dt=d,pct=int(pct),seed=int(seed),eps=i*.002)
  for label,idx in zip(['uniform','varying','uniform2','mixed','varying2','one','two'],[(3,2),(4,2),(3,3,2),(3,4,2),(4,4,2),(-1,1,2),(-2,2,2)]):
   out[label]=channel(idx)
  rows.append(out)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
