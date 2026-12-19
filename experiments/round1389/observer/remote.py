from estimator import solve
from measure import *
import sys
import json,re,hashlib
from pathlib import Path
def observe(trace,h):
 graph,_,speed,ok,_,_=solve(trace[:2401],h)
 if not ok:return None
 eig,U=np.linalg.eigh((4*np.eye(125)-graph)/8)
 bands=[np.where(np.abs(eig-l)<1e-9)[0] for l in np.unique(eig.round(11)) if l>1e-9]
 signal=trace[:,1]-1
 energy=np.sum((signal[:2401]@U)**2,axis=0)
 chosen=sorted(bands,key=lambda ix:float(energy[ix].sum()),reverse=True)[:2]
 if len(chosen)!=2:return None
 weights=[];readings=[];masses=[];gaps=[]
 for ix in sorted(chosen,key=lambda ix:-eig[ix[0]]):
  m=np.sqrt(eig[ix[0]])
  q=signal@U[:,ix]
  z=q[8:-8]-1j*velocity(q)/m
  u=q[0]/np.linalg.norm(q[0])
  v=np.array([-147,360,-450,400,-225,72,-10])@q[:7]/30
  w=v-u*(u@v)
  gap=np.linalg.norm(w)/np.linalg.norm(v)
  if gap<1e-6:return None
  weights.append(U[:,ix]@(u+1j*w/np.linalg.norm(w)))
  readings.append(z@(u+1j*w/np.linalg.norm(w)))
  masses.append(m);gaps.append(gap)
 return graph,speed,np.array(masses),np.stack(readings,axis=1),min(gaps),np.stack(weights,axis=1)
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
a0,b0,a1,b1=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
proj=np.stack([a0+1j*b0,a1+1j*b1],axis=1)/125
truth=np.zeros((125,125),bool)
for k in ['nx','px','ny','py']:truth[np.arange(125),vec(k)]=True
def run(name):
 records=json.loads(Path(name).with_suffix(".out").read_text())["rows"]
 scale,h,d,_,_,seed=Path(name).stem.split('_')
 h=float(h);d=float(d);seed=int(seed);T=30000
 a=np.memmap(name,dtype='<f8',mode='r',shape=(2*T+1,5,389))
 assert np.isfinite(a).all()
 rows=[]
 for i,e in [(0,0),(3,.006)]:
  rng=np.random.default_rng([1298,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,9:384].reshape(-1,3,125)
  X=clean[:,:,perm]
  noises=[1e-6,1e-5]
  prefix={n:rng.uniform(-n,n,X[:9601].shape) for n in noises}
  for noise in noises:
   trace=X.copy()
   trace[:9601]+=prefix[noise]
   trace[9601:15001]+=rng.uniform(-noise,noise,trace[9601:15001].shape)
   trace[15001:]+=np.random.default_rng([1357,seed,i,int(noise*1e7),round(h*10),round(d*1e5)]).uniform(-noise,noise,trace[15001:].shape)
   result=observe(trace,h)
   old,=[x for x in records if x['eps']==e and x['noise']==noise and x['stop']==T]
   assert (result is not None)==old['accepted']
   base=dict(beta=int(Path(name).stem.split('_')[4])/100,h=h,dt=d,eps=e,noise=noise,combined=old['combined'])
   target=(clean[:,1]-1)@proj
   ref=target[8:-8]-1j*velocity(target)/mass
   age0,ok0=readout(ref)
   available=False
   if result is not None:
    g,b,m,reading,gap,weights=result
    age,ok=readout(reading)
    delta=diff(age)-1
    for key,value in [('error',abs(age-age0).max()),('individual',abs(delta).max()),('pair',abs(delta[:,0]-delta[:,1]).max())]:
     assert abs(value-old[key])<1e-7
    available=old['inferred'] and old['bands'] and ok and ok0
   base.update(checked=result is not None,available=bool(available))
   for detector in ('known','inferred'):
    if detector=='known':
     if not ok0:continue
     field,W,B,Z=clean,proj,.95,ref
    else:
     if not available:continue
     field,W,B,Z=trace,weights,float(np.mean(b)),reading
    shells=(field[8:-8]-1)@W
    lap=((10+h)*(shells[:,2]-shells[:,1])+(10-h)*(shells[:,0]-shells[:,1]))/(10*h*h)
    term=-(B*lap/(mass*Z)).real
    correction=np.zeros_like(term)
    correction[1:]=np.cumsum(.25*(term[:-1]+term[1:]),axis=0)
    raw=np.unwrap(np.angle(Z),axis=0)
    for c in (1200,15000):
     for method,p in [('raw',raw),('spatial',raw-correction)]:
      rates=(p[2*c-16]-p[0])/(c-8)
      valid=bool((rates>0).all() and (np.diff(p[2*c:],axis=0)>0).all())
      age=(p[2*c:]-p[2*c])/rates
      delta=diff(age)-1
      y,x=age.T
      lo,hi=-2.,2.
      for _ in range(52):
       k=(lo+hi)/2
       r=y-k*x
       if r.argmax()>r.argmin():lo=k
       else:hi=k
      assert abs(k)<1.999
      rows.append(dict(base,detector=detector,B=B,c=c,method=method,valid=valid,peak=float(abs(y-x).max()),best=float(np.ptp(r)/2),individual=float(abs(delta).max()),pair=float(abs(delta[:,0]-delta[:,1]).max())))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(str(Path(n).with_suffix('.raw'))) for n in names},allow_nan=False))
