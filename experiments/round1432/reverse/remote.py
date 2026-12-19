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

def adjusted(age,loc):
 t=age*np.array(gains[loc][:2])
 r=diff(t)-1
 return float(max(abs(r).max(),abs(r[:,0]-r[:,1]).max())),float(abs(age[:,0]-age[:,1]).max()),float(abs(t[:,0]-t[:,1]).max())
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 rows=[]
 for old in records:
  if old['stop']!=29400:continue
  if old['eps'] not in ([.006] if train else [.003,.006,.01]) or old['noise']!=1e-6:continue
  i=[0,.001,.003,.006,.01].index(old['eps'])
  stop=old['stop'];h=old['h'];d=old['dt'];seed=old['seed']
  X=a[:2*stop+1,i]
  z=X[:,5:9:2]+1j*X[:,6:9:2]-1j*(X[:,9:13:2]+1j*X[:,10:13:2])/mass
  p=np.unwrap(np.angle(z),axis=0)
  old['other']=bool(old['readout'] and old['identified'] and old['core'] and old['retention']>=.5 and old['charge']<.001 and old['energy']<=1e-5)
  row=dict(seed=seed,h=h,dt=d,eps=old['eps'],stop=stop,other=old['other'],valid=False,passed=False,reduced=False)
  variants={step:dict(row,spacing=step) for step in [.5,1,2,5]}
  def record(loc,age):
   rate,_,before=adjusted(age,loc)
   x=diff(age)-1
   check=max(abs(abs(x).max()-(old['individual'] if loc=='observer' else max(old['ordinary'],old['central']))),abs(abs(x[:,0]-x[:,1]).max()-old['pair' if loc=='observer' else 'firstpair']))
   assert check<1e-7
   y=age*np.array(gains[loc][:2])
   key=loc+str(stop)
   if train:
    assert seed==145 and h==.5 and d==.0625
    ix=np.unique(np.r_[np.arange(0,len(y),1),len(y)-1])
    tables[key]=y[ix].tolist()
   allknots=np.array(tables[key])
   for step in [.5,1,2,5]:
    row=variants[step]
    knots=allknots[np.unique(np.r_[np.arange(0,len(allknots)-1,int(step*2)),len(allknots)-1])]
    assert (np.diff(knots,axis=0)>0).all() and (knots[0]==0).all()
    mid=knots.mean(1)
    out=np.empty_like(y)
    for k in (0,1):
     x=knots[:,k]
     j=np.clip(np.searchsorted(x,y[:,k])-1,0,len(x)-2)
     out[:,k]=mid[j]+(y[:,k]-x[j])*(mid[j+1]-mid[j])/(x[j+1]-x[j])
    assert np.diff(out,axis=0).min()>0
    if train and step==.5:assert abs(out[ix]-mid[:,None]).max()<1e-9
    r=diff(out)-1
    row[loc+'Check']=check
    row[loc+'Before']=before
    row[loc+'Baseline']=rate
    dev=out[:,0]-out[:,1]
    ix=np.flatnonzero(abs(dev)>.05)
    row[loc+'First']=None if not len(ix) else float(ix[0])*.5+(1200 if loc=='site' else 1204)
    row[loc+'Final']=float(dev[-1])
    row[loc+'Gap']=float(abs(out[:,0]-out[:,1]).max())
    row[loc+'Rate']=float(max(abs(r).max(),abs(r[:,0]-r[:,1]).max()))
  record('site',(p[2400:]-p[2400])/((p[2400]-p[0])/1200))
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  Y=X[:,13:].reshape(-1,3,125)[:,:,rng.permutation(125)]
  Y[:9601]+=rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[9601:]+=np.random.default_rng([1341,seed,i,round(h*10),round(d*1e5),10]).uniform(-1e-6,1e-6,Y[9601:].shape)
  result=observe(Y,h,old['estimate']) if old['B'] is not None and old['B']>0 else None
  assert (result is not None)==old['accepted']
  if result is not None and old['readable']:
   record('observer',readout(result[3])[0])
   for row in variants.values():
    row['valid']=True
    row['passed']=bool(old['other'] and all(row[k+'Rate']<=.0005 and row[k+'Gap']<=.05 for k in ['site','observer']))
    row['reduced']=all(row[k+'Gap']<=row[k+'Before']/10 for k in ['site','observer'])
  rows.extend(variants.values())
 return hashlib.sha256(a).hexdigest(),rows
out={n:run(n) for n in names}
if train:
 import gzip,base64
 packed={}
 for loc in ('site','observer'):
  y=np.array(tables[loc+'29400'],dtype='<f8')
  packed[loc]=[len(y),base64.b64encode(gzip.compress(y.tobytes())).decode()]
 print(json.dumps([packed,out],allow_nan=False))
else:print(json.dumps(out,allow_nan=False))
