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
win=np.hanning(3000)
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 s,h,d,k,pct,seed=map(float,Path(name).stem.split('_'))
 a0,b0,_,_=np.loadtxt('carriers.txt').reshape(8,4,125)[int(k)]
 rows=[];eps=[0,.001,.003,.006,.01]
 hits=[]
 for i in range(5):
  hit=np.flatnonzero(abs(a[:,i,4]/a[0,i,4]-1)>=.001)
  hits.append(float(hit[0]/2) if len(hit) else None)
 for end in range(1500,30001,1500):
  t=slice(2*end-3000,2*end);C=[]
  for i,e in enumerate(eps):
   x=a[t,i,134:259]-1
   z=np.fft.rfft(x.reshape(-1,25,5),axis=-1)[:,:,2]/5
   y=(z@V[:,:5].conj())*win[:,None]
   u=(x@(a0-1j*b0)/125)*win
   A=np.stack((u,u.conj()),axis=1)
   c,_,rank,_=np.linalg.lstsq(A,y,rcond=None)
   assert rank==2
   C.append(c)
   hit=hits[i]
   rows.append(dict(h=h,dt=d,beta=pct/100,carrier=int(k),eps=e,end=end,hit=hit,peak=float(abs(a[2*end-3000:2*end+1,i,4]/a[0,i,4]-1).max()),amp=float(np.linalg.norm(c)),negative=float(np.linalg.norm(c[0])),positive=float(np.linalg.norm(c[1])),fraction=float(np.linalg.norm(A@c)**2/np.linalg.norm(y)**2),nonlinear=None))
  for i in (2,3,4):
   v=C[i]-C[0]
   rows[-5+i]['nonlinear']=float(np.linalg.norm(v-eps[i]/eps[1]*(C[1]-C[0]))/np.linalg.norm(v))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
