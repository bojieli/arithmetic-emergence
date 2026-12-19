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
def stats(z,offset):
 p=np.unwrap(np.angle(z),axis=0)
 steps=np.diff(p,axis=0)
 ok=bool((abs(z/z[0])>.05).all() and steps.min()>0 and steps.max()<np.pi)
 if not offset:p=p[8:-8]
 d=p[4800:]-p[2400:-2400]
 if not (d>0).all():return False,None,None
 r=d[:,0]/d[:,1]
 low=1e6*(1-np.sqrt(np.minimum.accumulate(r)/np.maximum.accumulate(r)))
 ids=np.flatnonzero(low>500)
 return ok,float(low[-1]),float(2404+ids[0]*.5) if len(ids) else None
def run(name):
 a=np.memmap(name,dtype='<f8',mode='r',shape=(9601,5,388))
 assert np.isfinite(a).all()
 f=Path('../ae1762')/Path(name).name
 b=np.memmap(f,dtype='<f8',mode='r',shape=a.shape)
 d=json.loads(f.with_suffix('.out').read_text())
 assert hashlib.sha256(b).hexdigest()==d['sha256']
 overlap=float(abs(a[::4,:,5:]-b[:2401,:,5:]).max())
 return dict(overlap=overlap,sha256=hashlib.sha256(a).hexdigest(),rows=d['rows'])
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),allow_nan=False))
