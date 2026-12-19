import numpy as np,hashlib,re,json,math
from pathlib import Path
from measure import velocity,mass
P=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
assert abs(P@P.T/125-.5*np.eye(4)).max()<1e-12
def proj(x):return x@(P[::2]+1j*P[1::2]).T/125
M=np.eye(125)*4
for k in ['nx','px','ny','py']:
 ix=np.fromstring(re.search(k+r'\[125\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',',dtype=int)
 M[np.arange(125),ix]-=1
def graph(x):return proj(-x*((x*x)@M)/16)
def run(name):
 data=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
 _,h,d,_,pct,seed=Path(name).stem.split('_');h=float(h)
 rows=[]
 for i in [0,3]:
  b=data[:,i,9:384].reshape(-1,3,125)
  X=b[8:-8,1]
  q=proj(b[:,1]-1)
  v=velocity(q)
  z=q[8:-8]-1j*v/mass
  lap=.95*proj(((10-h)*(b[8:-8,0]-1)+(10+h)*(b[8:-8,2]-1)-20*(X-1))/(10*h*h))
  dz=v-1j*(graph(X)+lap)/mass
  scale=np.unwrap(np.angle(z),axis=0)
  rate=(scale[2384]-scale[0])/1192
  z=z[2400:];dz=dz[2400:]
  phase=np.diff(np.unwrap(np.angle(z),axis=0),axis=0)
  def rmsmax(delta):
   y=np.vstack([np.zeros(2),delta.cumsum(axis=0)])
   return float(abs((y[2400:]-y[:-2400])*1e6/(1200*rate)).max())
  w=(dz/z).imag
  coarse=(w[:-2]+4*w[1:-1]+w[2:])/6-phase[:-1]-phase[1:]
  err=max(rmsmax(np.repeat(coarse[j::2]/2,2,axis=0)) for j in [0,1])
  out=dict(eps=i*.002,coarse=err,minimum=float(abs(z/((q[8]-1j*v[0]/mass))).min()),negative=int((phase<0).sum()))
  A=z[:-1];B=.5*dz[:-1];C=3*(z[1:]-A)-2*B-.5*dz[1:];D=2*(A-z[1:])+B+.5*dz[1:]
  for n in (8,16):
   prev=A;ang=np.zeros_like(phase);total=(w[:-1]+w[1:])*.5
   for j in range(1,n+1):
    t=j/n
    cur=A+t*(B+t*(C+t*D))
    ang+=np.angle(cur*prev.conj())
    if j<n:total+=(4 if j%2 else 2)*((B+t*(2*C+3*t*D))/cur).imag
    prev=cur
   out['fine'+str(n)]=rmsmax(total/(3*n)-phase)
   out['turns'+str(n)]=int((abs(ang-phase)>np.pi).sum())
  rows.append(out)
 return hashlib.sha256(data).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
