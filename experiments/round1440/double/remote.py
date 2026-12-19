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
  plane=np.loadtxt("carriers.txt").reshape(8,4,25,5)[3,:2,:,0].T/np.sqrt(12.5)
  e,Q=np.linalg.eigh(-L[0]/8)
  Q=Q[:,abs(e-eig[0])<1e-9]
  assert abs(plane.T@plane-np.eye(2)).max()<1e-12 and abs(Q@Q.conj().T@plane-plane).max()<1e-12
  ordinary=field[4]@plane@plane.T
  same=field[4]@Q.conj()@Q.T
  light=field[2]@V[:,:5].conj()@V[:,:5].T
  def channel(x,y):
   f=(x*(y@L[2].T)+y*(x@L[0].T)+(x*y)@L[2].T)/80
   w=dot(v,f@V[:,:5].conj())
   ramp=np.arange(601)/600
   def quad(y):return integrate(y,[7,32,12,32,7])
   return quad(w[:601]*ramp)+quad(w[600:-600])+quad(w[-601:]*ramp[::-1])
  out=dict(h=h,dt=d,pct=int(pct),seed=int(seed),eps=i*.002)
  square=(plane[:,0]+1j*plane[:,1])**2
  D=np.stack([square.real,square.imag],axis=1)
  D-=D.mean(axis=0)
  D-=Q.real@(Q.real.T@D)
  assert np.linalg.matrix_rank(D)==2 and abs(Q.imag).max()<1e-12
  D=np.linalg.qr(D)[0]
  for suffix,start,width in [('',5000,.06),('_alt',4000,.04)]:
   raw=(a[2*start:30000,i,134:259].reshape(-1,25,5).mean(axis=2)-1)*10
   raw-=raw.mean(axis=1,keepdims=True)
   raw-=raw@Q.real@Q.real.T
   fr=np.fft.rfftfreq(len(raw),.5)*2*np.pi
   for tag,X in [('square',raw@D@D.T),('rest',raw-raw@D@D.T)]:
    F=np.fft.rfft(X,axis=0)
    sl=slice(12000-2*start,29801-2*start)
    slow,double=[np.fft.irfft(F*mask[:,None],axis=0)[sl] for mask in (fr<width,abs(fr-.8)<width)]
    for band,x in zip(['slow','double','other'],[slow,double,X[sl]-slow-double]):
     out[tag+'_'+band+suffix]=channel(x,light)
  rows.append(out)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
