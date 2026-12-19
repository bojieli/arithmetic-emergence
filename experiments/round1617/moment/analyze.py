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
def incident(t,r,width,center,null=False):
 c=np.sqrt(.95)/1.75
 lo=np.maximum(-1,(t-r/c-center)/width)
 hi=np.minimum(1,(t+r/c-center)/width)
 ix=lo<hi
 x,w=np.polynomial.legendre.leggauss(10)
 u=(lo[ix,None]*(1-x)+hi[ix,None]*(1+x))/2
 v=np.zeros_like(t)
 v[ix]=width**2*(hi[ix]-lo[ix])*c/(4*r)*(((1-u*u)**6*(.47915742374995507*(1-15*u*u) if null else 1))@w)/(12/np.sqrt(11)*(10/11)**5)
 return v
from functools import lru_cache
from scipy.fft import dst
@lru_cache(None)
def lattice(h,width,center,null=False):
 c=np.sqrt(.95)/1.75
 n=int(np.ceil((c*4800+86)/h))
 j=np.arange(1,n);u=(j*h/c-center)/width
 w=np.maximum(0.,1-u*u)
 D=12/np.sqrt(11)*(10/11)**5
 weight=np.sqrt(2/n)*np.sin(np.pi*j*round(10/h)/n)/10
 omega=2*c/h*np.sin(np.pi*j/(2*n))
 P=width*w**6/D
 V=-12*u*w**5/D
 if null:
  V=.47915742374995507*((1-15*u*u)*V-30*u*w**6/D)
  P=.47915742374995507*(1-15*u*u)*P
 A=weight*dst(c*P/2,type=1,norm='ortho')/omega
 B=weight*dst(c*V/2,type=1,norm='ortho')/omega**2
 def exact(t):return A@np.sin(omega*t)+B@(1-np.cos(omega*t))
 factor=2*np.cos(omega*.5)
 prev=A*np.sin(omega*1203.5)-B*np.cos(omega*1203.5)
 now=A*np.sin(omega*1204)-B*np.cos(omega*1204)
 base=B.sum()
 y=np.empty(7185)
 for k in range(len(y)):
  y[k]=base+now.sum()
  if k%400==0 or k==7184:assert abs(y[k]-exact(1204+.5*k))<1e-6
  prev,now=now,factor*now-prev
 return y
from scipy.interpolate import CubicSpline
table=np.fromfile('/dev/shm/ae1605/table.bin',dtype='<f8').reshape(2,-1,2)
assert hashlib.sha256(table).hexdigest()=="13f8df83befaafb160c028112f99eb0a60cbc6b2919350cc305325beb396bafd"
t=np.arange(7185)*.5
models=[CubicSpline(table[0,:,j],t,extrapolate=False) for j in range(2)]
paths={}
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 scale,h,d,code,probe,seed=Path(name).stem.split('_')
 scale=float(scale);truthB=.95/scale**2
 h=float(h);d=float(d);seed=int(seed);rows=[]
 e=[0,.01,.003][int(probe)]
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,9:13:2]+1j*a[:,:,10:13:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 A=lattice(h,576,2000);B0=lattice(h,576,2000,True)
 C=incident(t+1204,10.,576,2000);D=incident(t+1204,10.,576,2000,True)
 for i,(early,late) in enumerate([(0,0),(.02,0),(-.02,0),(0,.02),(0,-.02)]):
  lam=1.;e=.006
  tau=t+early*A+late*B0
  analytic=t+early*C+late*D
  steps=np.diff(p[:,i],axis=0)
  core=bool((abs(z[:,i]/z[0,i])>.05).all() and steps.min()>0 and steps.max()<np.pi)
  retention=float(a[:,i,2].min()/a[0,i,1])
  charge=float(abs(a[:,i,4]/a[0,i,4]-1).max())
  energy=float(abs(a[-1,i,0]/a[0,i,0]-1))
  rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  X=clean[:,:,perm]
  for noise in [1e-6,1e-5]:
   observed=X+rng.uniform(-noise,noise,X.shape)
   estimate,B=continuous(observed,h)
   identified=bool(estimate is not None and abs(estimate-lam)<.01 and B>0 and abs(np.sqrt(B/truthB)-1)<.01)
   result=observe(observed,h,estimate) if B is not None and B>0 else None
   x=dict(launch=float(a[0,i,0]),seed=seed,h=h,dt=d,arm=i,noise=noise,retention=retention,charge=charge,energy=energy,core=core,identified=identified,valid=False,passed=False)
   if result is not None:
    g,b,m,reading,gap=result
    exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
    inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/truthB)-1))<.01)
    bands=bool(np.max(abs(m-mass))<1e-8)
    age,ok=readout(reading)
    q=(clean[:,1]-1)@proj
    ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
    err=float(abs(age-ref).max())
    pred=np.stack([models[j](age[:-32,j]) for j in range(2)],axis=1)
    good=bool(core and retention>=.5 and charge<.001 and energy<=1e-5 and identified and inferred and bands and ok and valid and err<.05 and np.isfinite(pred).all() and np.diff(pred,axis=0).min()>0)
    x.update(valid=good,error=err,exact=exact)
    if good:
     paths[noise,i]=pred-tau[:-32,None]
     x['absolute']=float(abs(paths[noise,i]).max())
     x['gap']=float(abs(pred[:,0]-pred[:,1]).max())
     for length in [32,120,1200]:
      m=2*length
      def score(v):
       rates=(pred[m:]-pred[:-m])/(v[m:-32]-v[:-32-m])[:,None]-1
       return float(abs(rates).max()*1e6),float(abs(rates[:,0]-rates[:,1]).max()*1e6)
      x[str(length)]=score(tau)
      x['continuum'+str(length)]=score(analytic)
     x['passed']=bool(x['gap']<=.05 and max(max(x[k]) for k in ('32','120','1200'))<=500)
   rows.append(x)
 for noise in (1e-6,1e-5):
  if all((noise,i) in paths for i in range(5)):
   z,p,m,q,n=[paths[noise,i][2792:] for i in range(5)]
   row=next(x for x in rows if x['arm']==0 and x['noise']==noise)
   for parity,u,v in [('odd',(p-m)/2,(q-n)/2),('even',(p+m)/2-z,(q+n)/2-z)]:
    def stats(y):return [float(np.sqrt(np.mean(y*y))),float(abs(y).max()),*y[-1].tolist()]
    row[parity]=dict(F=stats(u),G=stats(v),ratio=float(np.linalg.norm(v)/np.linalg.norm(u)),projection=float(np.sum(u*v)/np.sum(u*u)))
 return hashlib.sha256(a).hexdigest(),rows
digest,rows=run(sys.argv[1])
print(json.dumps(dict(sha256=digest,rows=rows),allow_nan=False))
