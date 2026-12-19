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
def integrate(y,n):
 # Sum successive two-step panels separately for each starting parity
 s=np.zeros_like(y)
 for j in [0,1]:s[j+2::2]=np.cumsum((y[j:-2:2]+4*y[j+1:-1:2]+y[j+2::2])/6,axis=0)
 return s[n:]-s[:-n]
def run(name):
 data=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
 _,h,d,_,pct,seed=Path(name).stem.split('_');h=float(h)
 rows=[]
 for i in [0,3]:
  b=data[:,i,9:384].reshape(-1,3,125)
  X=b[8:-8,1];a=X.mean(axis=1,keepdims=True)
  q0=proj(b[:,1]-1);q=q0[8:-8]
  v=velocity(q0)
  v12=sum(2*(-1)**(k+1)*math.comb(12,6+k)/(k*math.comb(12,6))*(q0[8+k:len(q0)-8+k]-q0[8-k:len(q0)-8-k]) for k in range(1,7))
  z=q-1j*v/mass
  def measured(w):
   p=np.unwrap(np.angle(w),axis=0)
   scale=(p[2384]-p[0])/1192
   return ((p[4800:]-p[2400:-2400])/1200/scale-1)*1e6,scale
  true,den=measured(z)
  G=graph(X)
  base=-mass**2*a*a*q
  only=graph(a+2*((X-1)@P.T/125)@P)
  lap=.95*proj(((10-h)*(b[8:-8,0]-1)+(10+h)*(b[8:-8,2]-1)-20*(X-1))/(10*h*h))
  def expand(r):return np.column_stack((r,r[:,0]-r[:,1]))
  def rate(force):
   y=-(force/(mass*z)).real
   return expand((integrate(y[2400:],2400)/1200-integrate(y[:2385],2384)[0]/1192)/den*1e6)
  terms=dict(spatial=rate(lap),mean=rate(base+mass**2*q),carrier=rate(only-base),others=rate(G-only))
  true=expand(true)
  closure=float(abs(true-sum(terms.values())).max())
  sensitivity=float(abs(true-expand(measured(q-1j*v12/mass)[0])).max())
  for j,branch in enumerate(['ordinary','central','pair']):
   t=abs(true[:,j]).argmax()
   row=dict(h=h,dt=float(d),pct=int(pct),eps=[0,.006][i//3],branch=branch,end=2404+t/2,peak=true[t,j],closure=closure,sensitivity=sensitivity)
   for label,value in terms.items():row[label]=value[t,j];row[label+'_max']=abs(value[:,j]).max()
   rows.append(row)
 return hashlib.sha256(data).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
