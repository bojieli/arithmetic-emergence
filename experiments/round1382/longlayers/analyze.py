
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
a0,b0,a1,b1=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
proj=np.stack([a0+1j*b0,a1+1j*b1],axis=1)/125
truth=np.zeros((125,125),bool)
for k in ['nx','px','ny','py']:truth[np.arange(125),vec(k)]=True
def run(name,stop):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,388))[:2*stop+1]
 scale,h,d,code,probe,seed=Path(name).stem.split('_')
 scale=float(scale);truthB=.95
 h=float(h);d=float(d);seed=int(seed);rows=[]
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,9:13:2]+1j*a[:,:,10:13:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 rates=(p[2400]-p[0])/1200
 rate_error=(p[4800:]-p[2400:-2400])/(1200*rates)-1
 for i in range(5):
  lam=1.;e=.006;contrast=[0,.05,.15,.30,.50][i]
  worst=abs(np.column_stack((rate_error[:,i],rate_error[:,i,0]-rate_error[:,i,1]))).max(0)
  steps=np.diff(p[:,i],axis=0)
  core=bool((abs(z[:,i]/z[0,i])>.05).all() and steps.min()>0 and steps.max()<np.pi)
  retention=float(a[:,i,2].min()/a[0,i,1])
  charge=float(abs(a[:,i,4]/a[0,i,4]-1).max())
  energy=float(abs(a[-1,i,0]/a[0,i,0]-1))
  rng=np.random.default_rng([1298,seed,3,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  X=clean[:,:,perm]
  for noise in [1e-6,1e-5]:
   observed=X.copy()
   observed[:9601]+=rng.uniform(-noise,noise,X[:9601].shape)
   if stop>4800:observed[9601:]+=np.random.default_rng([1382,seed,int(noise*1e7),round(h*10),round(d*1e5)]).uniform(-noise,noise,X[9601:].shape)
   result=observe(observed,h,lam)
   identified=False
   x=dict(contrast=contrast,local_error=None,effective_error=None,estimate=None,split=None,seed=seed,h=h,dt=d,eps=e,noise=noise,accepted=result is not None,exact=False,inferred=False,bands=False,gap=None,readable=False,error=None,pair=None,individual=None,readout=False)
   if result is not None:
    g,b,m,reading,gap=result
    exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
    parity=(round(10/h)+perm//5)%2
    right=np.where(parity,contrast,-contrast)
    local=truthB/(1+np.stack([-right,right]))
    harmonic=2/(1/b[0]+1/b[1])
    le=float(np.max(abs(np.sqrt(b/local)-1)))
    he=float(np.max(abs(np.sqrt(harmonic/truthB)-1)))
    identified=bool(le<.01 and he<.01)
    inferred=bool(exact and identified)
    x.update(local_error=le,effective_error=he,estimate=float(np.mean(harmonic)),split=float(np.median(abs(b[1]-b[0])/(b[1]+b[0]))))
    bands=bool(np.max(abs(m-mass))<1e-8)
    age,ok=readout(reading)
    q=(clean[:,1]-1)@proj
    ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
    err=float(abs(age-ref).max())
    drift=diff(age)-1
    x.update(exact=exact,inferred=inferred,bands=bands,gap=float(gap),readable=ok,error=err,pair=float(abs(drift[:,0]-drift[:,1]).max()),individual=float(abs(drift).max()),readout=bool(inferred and bands and ok and valid and err<.05))
   timing=bool(x['readout'] and max(x['pair'],x['individual'])<=.0005)
   physical=bool(core and retention>=.5 and charge<.001 and energy<=1e-5 and worst.max()<=.0005)
   x.update(scale=scale,truthB=truthB,scaled=float(a[:,i,3].min()/a[0,i,1]),identified=identified,lam=lam,core=core,retention=retention,charge=charge,energy=energy,ordinary=float(worst[0]),central=float(worst[1]),firstpair=float(worst[2]),physical=physical,timing=timing,joint=timing and physical and identified)
   rows.append(x)
 return hashlib.sha256(a).hexdigest(),rows
_,prefix=run(sys.argv[1],4800)
digest,rows=run(sys.argv[1],15000)
print(json.dumps(dict(sha256=digest,rows=rows,prefix=prefix),allow_nan=False))
