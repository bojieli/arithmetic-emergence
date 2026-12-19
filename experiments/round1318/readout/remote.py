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
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,513))
 _,h,d,idx,_,seed=Path(name).stem.split('_')
 a0,b0,a1,b1=np.loadtxt('carriers.txt').reshape(8,4,125)[int(idx)]
 proj=np.stack((a0+1j*b0,a1+1j*b1),axis=1)/125
 h=float(h);d=float(d);seed=int(seed);rows=[]
 for i,e in enumerate([0,.001,.003,.006,.01]):
  rng=np.random.default_rng([1298,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,9:384].reshape(-1,3,125)
  X=clean[:,:,perm]
  for noise in [1e-6,1e-5]:
   result=observe(X+rng.uniform(-noise,noise,X.shape),h)
   x=dict(seed=seed,h=h,dt=d,eps=e,noise=noise,accepted=result is not None,exact=False,inferred=False,bands=False,gap=None,readable=False,error=None,pair=None,individual=None,readout=False)
   if result is not None:
    g,b,m,z,gap=result
    exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
    inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/.95)-1))<.01)
    bands=bool(np.max(abs(m-mass))<1e-8)
    age,ok=readout(z)
    q=(clean[:,1]-1)@proj
    ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
    err=float(abs(age-ref).max())
    drift=diff(age)-1
    x.update(exact=exact,inferred=inferred,bands=bands,gap=float(gap),readable=ok,error=err,pair=float(abs(drift[:,0]-drift[:,1]).max()),individual=float(abs(drift).max()),readout=bool(inferred and bands and ok and valid and err<.05))
   rows.append(x)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({name:run(name) for name in names},allow_nan=False))
