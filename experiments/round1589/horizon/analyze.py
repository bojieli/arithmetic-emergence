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
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 _,h,d,_,probe,seed=Path(name).stem.split('_')
 h=float(h);d=float(d);seed=int(seed);rows=[]
 e=[0,.01,.003][int(probe)]
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,9:13:2]+1j*a[:,:,10:13:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 rates=(p[2400]-p[0])/1200
 rate_error=(p[4800:]-p[2400:-2400])/(1200*rates)-1
 for i in range(5):
  lam=[.3125,.4375,.53125,.59375,.65625][i]
  worst=abs(np.column_stack((rate_error[:,i],rate_error[:,i,0]-rate_error[:,i,1]))).max(0)
  steps=np.diff(p[:,i],axis=0)
  core=bool((abs(z[:,i]/z[0,i])>.05).all() and steps.min()>0 and steps.max()<np.pi)
  retention=float(a[:,i,2].min()/a[0,i,1])
  charge=float(abs(a[:,i,4]/a[0,i,4]-1).max())
  energy=float(abs(a[-1,i,0]/a[0,i,0]-1))
  rng=np.random.default_rng([1560,seed,int(probe),round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  X=clean[:,:,perm]
  tail=np.random.default_rng([1589,seed,int(probe),round(h*10),round(d*1e5)])
  for noise in [1e-6,1e-5]:
   observed=X+np.concatenate((rng.uniform(-noise,noise,X[:19201].shape),tail.uniform(-noise,noise,X[19201:].shape)))
   estimate,B=continuous(observed,h)
   identified=bool(estimate is not None and abs(estimate-lam)<.01 and B>0 and abs(np.sqrt(B/.95)-1)<.01)
   result=observe(observed,h,estimate) if B is not None and B>0 else None
   x=dict(seed=seed,h=h,dt=d,eps=e,noise=noise,accepted=result is not None,exact=False,inferred=False,bands=False,gap=None,readable=False,error=None,pair=None,individual=None,readout=False)
   if result is not None:
    g,b,m,reading,gap=result
    exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
    inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/.95)-1))<.01)
    bands=bool(np.max(abs(m-mass))<1e-8)
    age,ok=readout(reading)
    q=(clean[:,1]-1)@proj
    ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
    err=float(abs(age-ref).max())
    drift=diff(age)-1
    x.update(exact=exact,inferred=inferred,bands=bands,gap=float(gap),readable=ok,error=err,pair=float(abs(drift[:,0]-drift[:,1]).max()),individual=float(abs(drift).max()),readout=bool(inferred and bands and ok and valid and err<.05))
   timing=bool(x['readout'] and max(x['pair'],x['individual'])<=.0005)
   physical=bool(core and retention>=.5 and charge<.001 and energy<=1e-5 and worst.max()<=.0005)
   x.update(estimate=estimate,B=B,identified=identified,lam=lam,core=core,retention=retention,charge=charge,energy=energy,ordinary=float(worst[0]),central=float(worst[1]),firstpair=float(worst[2]),physical=physical,timing=timing,joint=timing and physical and identified)
   rows.append(x)
 return hashlib.sha256(a).hexdigest(),rows
def columns(x):return np.column_stack([x,x[:,0]-x[:,1]])
def phase(z):return np.unwrap(np.angle(z),axis=0)
def rates(z):
 p=phase(z)
 cal=(p[2384]-p[0])/1192
 freq=(p[12001:]-p[9601:-2400])/1200
 return freq,cal,columns(freq/cal-1)
def peak(r):return float(abs(r).max())
from scipy.optimize import linprog
def optimize(freq):
 assert freq.min()>0
 top=freq.max(0);bottom=freq.min(0)
 individual=float(((top-bottom)/(top+bottom)).max())
 f,g=freq.T
 ix=set(np.r_[freq.argmax(0),freq.argmin(0)].tolist())
 for iteration in range(100):
  idx=sorted(ix)
  a,b=f[idx],g[idx]
  z=np.zeros(len(a));one=z+1
  mat=np.vstack([np.column_stack([a,z]),np.column_stack([z,b]),np.column_stack([a,-b])])
  target=np.r_[one,one,z]
  lhs=np.vstack([mat,-mat])
  bounds=np.r_[target,-target]
  res=linprog([0.,0.,1.],A_ub=np.column_stack([lhs,-np.ones(len(lhs))]),b_ub=bounds,bounds=(0,None),method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
  assert res.success
  x,y,lower=res.x
  err=abs(columns(freq*np.array([x,y])-1))
  upper=float(err.max())
  assert upper+1e-9>=individual and min(x,y)>0
  if abs(upper-lower)<1e-8:
   return dict(lower=max(float(lower),individual),upper=upper,individual=individual,x=float(x),y=float(y),windows=len(ix))
  ix.update(err.argmax(0).tolist())
 raise ValueError('no convergence')
def series(q):
 p=phase(q[8:-8]-1j*velocity(q)/mass)
 t=np.arange(2385)*.5-596
 fit=t@p[:2385]/(t@t)
 endpoint=(p[2384]-p[0])/1192
 return (p[4800:]-p[2400:-2400])/1200,fit,endpoint

def horizon(name):
 a=np.memmap(name,dtype='<f8',mode='r',shape=(38401,5,388))
 f=Path('../ae1560')/Path(name).name
 old=np.memmap(f,dtype='<f8',mode='r',shape=(19201,5,388))
 digest=hashlib.sha256(old).hexdigest()
 assert digest==json.loads(f.with_suffix('.out').read_text())['sha256']
 delta=float(abs(old[:,:,5:]-a[:19201,:,5:]).max())
 rows=[]
 for i in range(5):
  u=a[:,i]
  core=series(u[:,5:9:2]+1j*u[:,6:9:2])[0]
  remote=series((u[:,13:].reshape(-1,3,125)[:,1]-1)@proj)[0]
  def pool(start,stop):return np.vstack([x[start:stop] for x in (core,remote)])
  train=optimize(pool(0,4785))
  inv=np.array([train['x'],train['y']])
  first=peak(columns(pool(7201,14385)*inv-1))
  last=peak(columns(pool(16801,None)*inv-1))
  r=dict(first=first,last=last,train=train['upper'],delta=delta)
  prev=0
  for horizon in (9600,14400,19200):
   sol=optimize(pool(0,2*horizon+1-4816))
   assert sol['upper']>=prev-1e-8
   prev=sol['lower']
   for k in ['upper','lower','individual']:r[k+str(horizon)]=sol[k]
  rows.append(r)
 return digest,rows
if __name__=='__main__':
 digest,rows=run(sys.argv[1])
 reference,limits=horizon(sys.argv[1])
 print(json.dumps(dict(sha256=digest,rows=rows,reference=reference,limits=limits),allow_nan=False))
