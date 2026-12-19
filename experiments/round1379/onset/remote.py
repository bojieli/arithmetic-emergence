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
 records=json.loads(Path(name).with_suffix(".out").read_text())["rows"]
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
 rows=[]
 for i,e in enumerate([0,.001,.003,.006,.01]):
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
   def first(mask,t=0):
    ix=np.flatnonzero(mask)
    return t+int(ix[0])*.5 if len(ix) else None
   def unread(w,start):
    inc=np.diff(np.unwrap(np.angle(w),axis=0),axis=0)
    bad=(abs(w)/abs(w[0])).min(axis=1)<=.05
    offset=2400 if start==4 else 0
    if offset and (np.unwrap(np.angle(w),axis=0)[2384]<=np.angle(w[0])).any():return 1200
    bad[:offset]=False
    bad[offset+1:]|=((inc[offset:]<=0)|(inc[offset:]>=np.pi)).any(axis=1)
    return first(bad,start)
   r=(phase[4800:,i]-phase[2400:-2400,i])/phase[2400,0]-1
   row=dict(h=h,dt=d,beta=int(Path(name).stem.split('_')[4])/100,eps=e,noise=noise)
   times=dict(charge=first(abs(a[:,i,4]/a[0,i,4]-1)>=.001),loss=first(a[:,i,2]/a[0,i,1]<.5),added=first(abs(shifts[:,i,0]-shifts[:,i,1])>=.05),core=unread(z[:,i],0),site=first((abs(r).max(axis=1)>.0005)|(abs(r[:,0]-r[:,1])>.0005),2400),graph=1200,reading=None,age=None,observer=None)
   if result is not None:
    g,b,m,reading,gap=result
    if np.array_equal(g,truth[np.ix_(perm,perm)]) and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/.95)-1))<.01 and np.max(abs(m-mass))<1e-8:
     times['graph']=None
     target=(clean[:,1]-1)@proj
     refz=target[8:-8]-1j*velocity(target)/mass
     aa,ok=readout(reading);ref,valid=readout(refz)
     bad=[t for t in (unread(reading,4),unread(refz,4)) if t!=None]
     times['reading']=min(bad) if bad else None
     times['age']=first(abs(aa-ref).max(axis=1)>=.05,1204)
     err=diff(aa)-1
     times['observer']=first((abs(err).max(axis=1)>.0005)|(abs(err[:,0]-err[:,1])>.0005),2404)
   old=[x for x in records if x['noise']==noise and x['eps']==e]
   assert len(old)==4
   for x in old:
    predicted=x['energy']<=1e-5 and all(t==None or t>x['stop']-(4 if k in ['observer','reading','age'] else 0) for k,t in times.items())
    assert predicted==x['combined'],(row,x['stop'],times)
   events=[(t,k) for k,t in times.items() if t!=None]
   row.update(times)
   row.update(earliest=min(events)[0] if events else None,limiter=','.join(k for t,k in events if t==min(events)[0]) if events else 'censored',energy=old[-1]['energy'],passed=old[-1]['combined'])
   rows.append(row)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(str(Path(n).with_suffix('.raw'))) for n in names},allow_nan=False))
