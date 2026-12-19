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
 data=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 _,h,d,_,pct,seed=Path(name).stem.split('_');h=float(h)
 rows=[]
 for ref in names[name]:
  i=0 if ref['eps']==0 else 3
  b=data[:,i,9:384].reshape(-1,3,125)
  X=b[8:-8,1];a=X.mean(axis=1,keepdims=True)
  q0=proj(b[:,1]-1);q=q0[8:-8]
  v=velocity(q0)
  z=q-1j*v/mass
  G=graph(X)
  base=-mass**2*a*a*q
  only=graph(a+2*((X-1)@P.T/125)@P)
  lap=.95*proj(((10-h)*(b[8:-8,0]-1)+(10+h)*(b[8:-8,2]-1)-20*(X-1))/(10*h*h))
  phase=np.unwrap(np.angle(z),axis=0)
  freq=(phase[2384]-phase[0])/1192
  idx=np.array([int(t*2)-8 for t,x,y in ref['witness']])
  y,x=((phase[idx]-phase[2400])/freq).T
  assert abs(np.array(ref['witness'])[:,1:]-np.stack((x,y),axis=1)).max()<1e-7
  slope=(y[2]-y[0])/(x[2]-x[0])
  bound=(y[1]-y[0]-slope*(x[1]-x[0]))/2
  assert abs(abs(bound)-ref['lower'])<1e-7
  l,m,r=idx
  frac=(m-l)/(r-l)
  def panel(arr):
   n=len(arr)-1
   trap=(arr.sum()-.5*(arr[0]+arr[-1]))*.5
   tail=0
   if n==1:return np.array([trap,trap])
   if n%2:
    tail=3/16*(arr[-4]+3*arr[-3]+3*arr[-2]+arr[-1])
    arr=arr[:-3]
   simp=((arr[:-2:2]+4*arr[1:-1:2]+arr[2::2]).sum()/6+tail)
   return np.array([simp,trap])
  def term(force):
   rate=-(force/(mass*z)).real/freq
   pair=rate[:,0]-slope*rate[:,1]
   return ((1-frac)*panel(pair[l:m+1])-frac*panel(pair[m:r+1]))/2
  terms=dict(spatial=term(lap),mean=term(base+mass**2*q),carrier=term(only-base),others=term(G-only))
  row=dict(beta=ref['beta'],h=h,dt=float(d),eps=ref['eps'],bound=float(bound),closure=float(abs(bound-sum(terms.values())[0])),sensitivity=float(max(abs(v[1]-v[0]) for v in terms.values())))
  row.update({k:float(v[0]) for k,v in terms.items()})
  rows.append(row)
 return hashlib.sha256(data).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
