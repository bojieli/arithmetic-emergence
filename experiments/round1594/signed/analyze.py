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
def signal(z):
 p=np.unwrap(np.angle(z),axis=0)
 steps=np.diff(p,axis=0)
 readable=bool((abs(z/z[0])>.05).all() and steps.min()>0 and steps.max()<np.pi)
 d=p[4800:]-p[2400:-2400]
 if not np.all(d>0):return None,dict(readable=False)
 def ratio(v):return np.log(v[:,0]/v[:,1])
 def bound(x):return float(-1e6*np.expm1(-np.ptp(x)/2))
 x=ratio(d)
 avg=ratio(np.lib.stride_tricks.sliding_window_view(d,49,axis=0).mean(2))
 return x,dict(readable=readable,fixed=bound(x[[523,14367]]),scan=bound(x),smooth=bound(avg))
def rms(x):return float(np.sqrt(np.mean(x*x)))
def run(name):
 shape=(19201,5,388)
 a=np.memmap(name,dtype='<f8',mode='r',shape=shape)
 assert np.isfinite(a).all()
 old=Path('../ae1560')/Path(name).name
 ref=np.memmap(old,dtype='<f8',mode='r',shape=shape)
 digest=hashlib.sha256(ref).hexdigest()
 assert digest==json.loads(old.with_suffix('.out').read_text())['sha256']
 delta=float(abs(a[:,4]-ref[:,4]).max())
 rows=[];pairs=[]
 for loc in ['core','remote']:
  histories=[]
  for i,e in enumerate([0,-.005,.005,-.01,.01]):
   u=a[:,i]
   if loc=='core':
    q=u[:,5:9:2]+1j*u[:,6:9:2]
    v=u[:,9:13:2]+1j*u[:,10:13:2]
    z=(q-1j*v/mass)[8:-8]
   else:
    q=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
    z=q[8:-8]-1j*velocity(q)/mass
   x,r=signal(z)
   histories.append(x)
   rows.append(dict(loc=loc,eps=e,energy=float(abs(u[-1,0]/u[0,0]-1)),charge=float(abs(u[:,4]/u[0,4]-1).max()),retention=float(u[:,2].min()/u[0,1]),**r))
  if all(v is not None for v in histories):
   zero,minus,plus,m,p=histories
   even=(m+p)*.5-zero
   weak=(minus+plus)*.5-zero
   odd=(p-m)*.5
   pairs.append(dict(loc=loc,even=rms(even),weak=rms(weak),odd=rms(odd),weakOdd=rms((plus-minus)*.5),ratio=rms(even)/rms(weak) if rms(weak)>0 else None))
 return dict(sha256=hashlib.sha256(a).hexdigest(),reference=digest,zero=hashlib.sha256(a[:,0].tobytes()).hexdigest(),delta=delta,rows=rows,pairs=pairs)
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),allow_nan=False))
