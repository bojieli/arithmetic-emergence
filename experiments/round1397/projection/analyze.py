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
def run(name):
 scale,h,d,_,_,seed=Path(name).stem.split('_')
 h=float(h);d=float(d);seed=int(seed);T=30000
 a=np.memmap(name,dtype='<f8',mode='r',shape=(2*T+1,5,389))
 assert np.isfinite(a).all()
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 phase=np.unwrap(np.angle(z),axis=0)
 phase-=phase[:1].copy()
 shifts=(phase-phase[:,0:1])/(phase[9600,0]/4800)
 ref=Path('/dev/shm/ae1383')/Path(name).name
 old=np.memmap(ref,dtype='<f8',mode='r',shape=a.shape)
 assert hashlib.sha256(old).hexdigest()==json.loads(ref.with_suffix('.out').read_text())['sha256']
 assert np.array_equal(old[:,0],a[:,0])
 r=old[:,:,5:9:2]+1j*old[:,:,6:9:2]-1j*(old[:,:,384:388:2]+1j*old[:,:,385:388:2])/mass
 ph=np.unwrap(np.angle(r),axis=0)
 ph-=ph[:1].copy()
 sh=(ph-ph[:,0:1])/(ph[9600,0]/4800)
 original=sh[:,:,0]-sh[:,:,1]
 rows=[]
 for i,e in enumerate([0,.006,-.006,.006,-.006]):
  stream=[0,3,3,3,3][i]
  rng=np.random.default_rng([1298,seed,stream,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,9:384].reshape(-1,3,125)
  X=clean[:,:,perm]
  noises=[1e-6,1e-5]
  prefix={n:rng.uniform(-n,n,X[:9601].shape) for n in noises}
  for noise in noises:
   trace=X.copy()
   trace[:9601]+=prefix[noise]
   trace[9601:15001]+=rng.uniform(-noise,noise,trace[9601:15001].shape)
   trace[15001:]+=np.random.default_rng([1357,seed,stream,int(noise*1e7),round(h*10),round(d*1e5)]).uniform(-noise,noise,trace[15001:].shape)
   result=observe(trace,h)
   for stop in [4800,7500,15000,T]:
    n=2*stop+1
    inc=np.diff(phase[:n,i],axis=0)
    core=bool((abs(z[:n,i])/abs(z[0,i])).min()>.05 and inc.min()>0 and inc.max()<np.pi)
    retention=float(a[:n,i,2].min()/a[0,i,1])
    scaled=float(a[:n,i,388].min()/a[0,i,1])
    assert 0<retention<=scaled+1e-12
    drift=float(abs(a[:n,i,4]/a[0,i,4]-1).max())
    extra=float(abs(shifts[:n,i,0]-shifts[:n,i,1]).max())
    x=dict(initial=float(a[0,i,0]),nonneutral=float(a[0,i,1]),charge0=float(a[0,i,4]),scale=float(scale),seed=seed,h=h,dt=d,eps=e,noise=noise,stop=stop,accepted=result is not None,exact=False,inferred=False,bands=False,readable=False,error=None,pair=None,individual=None,readout=False,retained=retention>=.5,retention=retention,scaled=scaled,core=core,drift=drift,extra=extra,energy=float(abs(a[n-1,i,0]/a[0,i,0]-1)))
    if result is not None:
     g,b,m,reading,gap=result
     exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
     inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/.95)-1))<.01)
     bands=bool(np.max(abs(m-mass))<1e-8)
     age,ok=readout(reading[:n-16])
     target=(clean[:n,1]-1)@proj
     ref,valid=readout(target[8:-8]-1j*velocity(target)/mass)
     err=float(abs(age-ref).max())
     delta=diff(age)-1
     x.update(exact=exact,inferred=inferred,bands=bands,readable=ok,error=err,pair=float(abs(delta[:,0]-delta[:,1]).max()),individual=float(abs(delta).max()),readout=bool(inferred and bands and ok and valid and err<.05))
    x['timing']=bool(x['readout'] and max(x['pair'],x['individual'])<=.0005)
    def rates(base):
     e=(phase[4800:n,i]-phase[2400:n-2400,i])/phase[2400,base]-1
     return float(abs(e[:,0]).max()),float(abs(e[:,1]).max()),float(abs(e[:,0]-e[:,1]).max())
    r=rates(0)
    x.update(rate0=r[0],rate1=r[1],firstpair=r[2],selfpeak=max(rates(i)),firstpass=max(r)<=.0005)
    common=core and drift<.001 and extra<.05
    x['physical']=common and x['retained']
    x['joint']=x['physical'] and x['timing']
    x['scaled_joint']=common and scaled>=.5 and x['timing']
    x['combined']=x['joint'] and x['firstpass'] and x['energy']<=1e-5
    y=shifts[:n,:,0]-shifts[:n,:,1]
    x['component']=['zero','parallel','parallel','perpendicular','perpendicular'][i]
    def parts(u,j):return (u[:,j]-u[:,j+1])/2,(u[:,j]+u[:,j+1])/2
    po,pe=parts(y,1);qo,qe=parts(y,3);fo,fe=parts(original[:n],3)
    def pk(v):return float(abs(v).max())
    x.update(parOdd=pk(po),parEven=pk(pe),perpOdd=pk(qo),perpEven=pk(qe),fullOdd=pk(fo),fullEven=pk(fe),oddResidual=pk(fo-po-qo),evenResidual=pk(fe-pe-qe))
    rows.append(x)
 return dict(sha256=hashlib.sha256(a).hexdigest(),rows=rows)
print(json.dumps(run(sys.argv[1]),allow_nan=False))
