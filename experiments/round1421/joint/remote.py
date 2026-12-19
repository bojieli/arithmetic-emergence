from fit import continuous
from estimator import solve
from measure import *
import sys
import json,re,hashlib
from pathlib import Path
def observe(trace,h,lam):
 graph,_,speed,ok,_,_=solve(trace[:2401],h,lam)
 if not ok:return None
 eig,U=np.linalg.eigh((4*np.eye(125)-graph)/8)
 bands=[np.where(np.abs(eig-l)<1e-9)[0] for l in np.unique(eig.round(11)) if l>1e-9]
 signal=trace[:,1]-1
 energy=np.sum((signal[:2401]@U)**2,axis=0)
 chosen=sorted(bands,key=lambda ix:float(energy[ix].sum()),reverse=True)[:2]
 if len(chosen)!=2:return None
 readings=[];masses=[];gaps=[]
 for ix in sorted(chosen,key=lambda ix:-eig[ix[0]]):
  m=np.sqrt(eig[ix[0]])
  q=signal@U[:,ix]
  z=q[8:-8]-1j*velocity(q)/m
  u=q[0]/np.linalg.norm(q[0])
  v=np.array([-147,360,-450,400,-225,72,-10])@q[:7]/30
  w=v-u*(u@v)
  gap=np.linalg.norm(w)/np.linalg.norm(v)
  if gap<1e-6:return None
  readings.append(z@(u+1j*w/np.linalg.norm(w)))
  masses.append(m);gaps.append(gap)
 return graph,speed,np.array(masses),np.stack(readings,axis=1),min(gaps)
def readout(z):
 p=np.unwrap(np.angle(z),axis=0)
 rates=(p[2384]-p[0])/1192
 age=(p[2400:]-p[2400])/rates
 steps=np.diff(p[2400:],axis=0)
 ok=bool((rates>0).all() and steps.min()>0 and steps.max()<np.pi and (abs(z[2400:])/abs(z[0])).min()>.05)
 return age,ok
def vec(k):
 a=np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',')
 return np.tile(a,5) if len(a)==25 else a.astype(int)
proj=np.stack([vec('r0')+1j*vec('i0'),vec('r1')+1j*vec('i1')],axis=1)/125
truth=np.zeros((125,125),bool)
for k in ['nx','px','ny','py']:truth[np.arange(125),vec(k)]=True
gains=json.loads(Path("gains.json").read_text())
def adjusted(age,loc):
 t=age*np.array(gains[loc][:2])
 r=diff(t)-1
 return float(max(abs(r).max(),abs(r[:,0]-r[:,1]).max())),float(abs(age[:,0]-age[:,1]).max()),float(abs(t[:,0]-t[:,1]).max())
def feasible(x,y,ages=None):
 e=.0005
 l,u=(1-e)/x.min(),(1+e)/x.max()
 v,w=(1-e)/y.min(),(1+e)/y.max()
 if l>u or v>w:return False,float(max(l-u,v-w)),None
 m=x/y;z=e/y
 if ages is not None:
  u,vv=ages[1:].T
  m=np.r_[m,u/vv];z=np.r_[z,.05/vv]
 def gap(a):
  q=m*a
  i,j=(q-z).argmax(),(q+z).argmin()
  low=max(v,q[i]-z[i]);high=min(w,q[j]+z[j])
  slope=(m[i] if low>v else 0)-(m[j] if high<w else 0)
  return high*-1+low,slope,(low+high)/2
 left,right=l,u
 for _ in range(42):
  a=(left+right)/2
  if gap(a)[1]>0:right=a
  else:left=a
 g,s,b=gap(a)
 # The active affine support on each side bounds the minimum on that side.
 gl,sl,_=gap(left);gr,sr,_=gap(right)
 lower=min(gl+min(0,sl*(l-left)),gr+min(0,sr*(u-right)),gl+min(0,sl*(right-left)))
 assert abs(lower-g)<1e-10
 if lower>0:return False,float(lower),None
 peak=max(abs(a*x-1).max(),abs(b*y-1).max(),abs(a*x-b*y).max())
 assert peak<=e+1e-12
 if ages is not None:assert max(abs(a*u-b*vv))<=.05+1e-8
 return True,float(g),float(peak)
def witness(age,L):
 u,v=age[1:].T
 assert min(v)>0
 l,r=min(u/v),max(u/v)
 for _ in range(45):
  c=(l+r)/2
  z=u-c*v
  if z.max()+z.min()>0:l=c
  else:r=c
 i,j=int(z.argmax()),int(z.argmin())
 bound=L*abs(u[i]*v[j]-u[j]*v[i])/(v[i]+v[j])
 assert abs(bound-L*max(abs(z)))<1e-8
 return dict(bound=bound,L=L,i=i+1,j=j+1,ui=u[i],uj=u[j],vi=v[i],vj=v[j])
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(73501,5,388))
 records=json.loads(Path(name).read_text())['rows']
 rows=[]
 for old in records:
  if old['eps']!=.006 or old['noise']!=1e-6:continue
  stop=old['stop'];h=old['h'];d=old['dt'];seed=old['seed']
  X=a[:2*stop+1,3]
  z=X[:,5:9:2]+1j*X[:,6:9:2]-1j*(X[:,9:13:2]+1j*X[:,10:13:2])/mass
  p=np.unwrap(np.angle(z),axis=0)
  def record(loc,age):
   check=max(abs(val-old[loc+key]) for key,val in zip(['Rate','Gap','Adjusted'],adjusted(age,loc)))
   assert check<1e-7
   x,y=diff(age).T
   w=witness(age,.9995/x.min())
   rate,margin,peak=feasible(x,y)
   joint=bool(rate and w['bound']<=.05 and feasible(x,y,age)[0])
   reset=1200 if loc=='site' else 1204
   rows.append(dict(seed=seed,h=h,dt=d,stop=stop,location=loc,check=check,frozen=old[loc+'Rate']<=.0005,rate=rate,joint=joint,margin=margin,t1=reset+w['i']/2,t2=reset+w['j']/2,**w))
  record('site',(p[2400:]-p[2400])/((p[2400]-p[0])/1200))
  rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
  Y=X[:,13:].reshape(-1,3,125)[:,:,rng.permutation(125)]
  Y[:9601]+=rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[9601:]+=np.random.default_rng([1341,seed,3,round(h*10),round(d*1e5),10]).uniform(-1e-6,1e-6,Y[9601:].shape)
  result=observe(Y,h,old['estimate']) if old['B'] is not None and old['B']>0 else None
  assert (result is not None)==old['accepted']
  if result is not None and old['readable']:record('observer',readout(result[3])[0])
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
