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
def feasible(x,y,e):
 l,u=(1-e)/x.min(),(1+e)/x.max()
 v,w=(1-e)/y.min(),(1+e)/y.max()
 if l>u or v>w:return False,float(max(l-u,v-w)),None
 m=x/y;z=e/y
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
 return True,float(a),float(b)
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 _,h,d,_,_,seed=Path(name).stem.split('_')
 h=float(h);d=float(d);seed=int(seed)
 rows=[]
 for i in ([3] if train else [2,3,4]):
  old=json.loads(Path(name).read_text())['rows'][10+2*i]
  z=a[:,i,5:9:2]+1j*a[:,i,6:9:2]-1j*(a[:,i,9:13:2]+1j*a[:,i,10:13:2])/mass
  def record(loc,X,t,values):
   x,y=X.T
   errors=np.stack([abs(x-1),abs(y-1),abs(x-y)],axis=1)
   assert abs(errors.max(axis=0)-values).max()<1e-7
   if train:
    lo,hi=0.,.001
    for _ in range(21):
     mid=(lo+hi)/2
     if feasible(x,y,mid)[0]:hi=mid
     else:lo=mid
    ok,a0,b0=feasible(x,y,hi)
    assert ok
    gains[loc]=[a0,b0,hi]
   u,v,_=gains[loc]
   new=[float(abs(u*x-1).max()),float(abs(v*y-1).max()),float(abs(u*x-v*y).max())]
   other=old['identified'] and old['readout'] and old['core'] and old['retention']>=.5 and old['charge']<.001 and old['energy']<=1e-5
   rows.append(dict(seed=seed,h=h,dt=d,eps=old['eps'],location=loc,other=other,original=float(errors.max()),ordinary=new[0],central=new[1],pair=new[2],peak=max(new)))
  p=np.unwrap(np.angle(z),axis=0)
  X=(p[4800:]-p[2400:-2400])/(p[2400]-p[0])
  record('site',X,2400+np.arange(len(X))/2,[old[k] for k in ('ordinary','central','firstpair')])
  if i:
   rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
   Y=a[:,i,13:].reshape(-1,3,125)[:,:,rng.permutation(125)]
   Y[:9601]+=rng.uniform(-1e-6,1e-6,Y[:9601].shape)
   Y[9601:]+=np.random.default_rng([1341,seed,i,round(h*10),round(d*1e5),10]).uniform(-1e-6,1e-6,Y[9601:].shape)
   result=observe(Y,h,old['estimate'])
   assert (result is not None)==old['accepted']
   if result is None:continue
   age,ok=readout(result[3]);X=diff(age)
   assert abs(abs(X-1).max()-old['individual'])<1e-7 and abs(abs(X[:,0]-X[:,1]).max()-old['pair'])<1e-7
   record('observer',X,2404+np.arange(len(X))/2,[*abs(X-1).max(axis=0),old['pair']])
 return hashlib.sha256(a).hexdigest(),rows
out={n:run(n) for n in names}
print(json.dumps([gains,out] if train else out,allow_nan=False))
