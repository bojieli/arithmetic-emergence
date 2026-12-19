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
import numpy as np
def measure(d):
 y=d.mean(2)
 idx=np.argmax(y,axis=0)
 peaks=y[idx,np.arange(3)]
 def arrival(v):
  hits=y>=v
  j=hits.argmax(0)
  if not hits.any(0).all() or j.min()==0:return None
  low=y[j-1,np.arange(3)]
  high=y[j,np.arange(3)]
  return .5*(j-1+(v-low)/(high-low))
 def speed(t):
  if t is None or np.diff(t).min()<=0:return None
  return [float(1024/(t[2]-t[0])),*list(512/np.diff(t))]
 half=arrival(.5*peaks)
 shape=[]
 for i in range(2):
  u=y[:,i];v=y[:,i+1]
  lag=int(idx[i+1]-idx[i])
  shape.append(float(np.dot(u[:-lag],v[lag:])/(np.linalg.norm(u)*np.linalg.norm(v))) if lag>0 and min(np.linalg.norm(u),np.linalg.norm(v))>0 else None)
 label=np.argmax(d,axis=0)*.5
 valid=bool(np.all((peaks>.002)&(peaks<.06)) and min(idx)>0 and max(idx)<len(y)-1 and all(x is not None and x>=.9 for x in shape) and speed(idx*.5) is not None)
 return dict(speed=speed(idx*.5),half=speed(half),fixed=speed(arrival(.002)),times=(idx*.5).tolist(),peaks=peaks.tolist(),similarity=shape,spread=np.ptp(label,axis=1).tolist(),valid=valid)

def run(name):
 shape=(9601,10,763)
 a=np.memmap(name,dtype='<f8',mode='r',shape=shape)
 assert np.isfinite(a).all()
 assert np.max(abs(a[0,:,5:]-a[0,0,5:]))<1e-11
 assert np.ptp(a[0,:,4])<1e-10
 for j in (5,9):assert np.ptp(np.linalg.norm(a[0,:,j:j+2],axis=1))<1e-12
 rows=[]
 for i,lam in enumerate(range(10)):
  u=a[:,i,:388]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
  core,bound,first=stats(q-1j*v/mass,0)
  far,remote,_=stats(r[8:-8]-1j*velocity(r)/mass,8)
  retention=u[:,2]/u[0,1]
  ids=np.flatnonzero(retention<.5)
  err=u[:,5:9]-a[:,0,5:9]
  rms=lambda stop:float(np.linalg.norm(err[:stop])/np.linalg.norm(a[:stop,0,5:9]))
  rows.append(dict(early=rms(2401),full=rms(len(a)),launch=float(u[0,0]/a[0,0,0]-1),arm=lam,lam=1.,core=core,bound=bound,first=first,far=far,remote=remote,retention=float(retention.min()),loss=float(ids[0]*.5) if len(ids) else None,scaled=float(u[:,3].min()/u[0,1]),energy=float(abs(u[-1,0]/u[0,0]-1)),charge=float(abs(u[:,4]/u[0,4]-1).max())))
 probes=a[:,:,388:].reshape(len(a),10,3,125)
 diff=(probes[:,:5]-probes[:,5:])*.5
 flight=[measure(diff[:,i]) for i in range(5)]
 return dict(flight=flight,sha256=hashlib.sha256(a).hexdigest(),rows=rows)
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),allow_nan=False))
