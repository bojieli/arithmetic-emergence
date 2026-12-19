training=False
import numpy as np,base64,json,hashlib
from pathlib import Path
exec(Path('analyze.py').read_text().split('def run(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r').reshape(-1,5,388)
 digest=hashlib.sha256(a).hexdigest()
 records=json.loads(Path(name).read_text())['rows']
 arrays=[]
 for i in ([2,3] if training else [2,3,4]):
  row,=[r for r in records if r['stop']==29400 and r['noise']==1e-6 and r['eps']==[0,.001,.003,.006,.01][i]]
  h,d,seed=row['h'],row['dt'],row['seed']
  X=a[:58801,i]
  z=X[:,5:9:2]+1j*X[:,6:9:2]-1j*(X[:,9:13:2]+1j*X[:,10:13:2])/mass
  p=np.unwrap(np.angle(z),axis=0)
  site=(p[2400:]-p[2400])/((p[2400]-p[0])/1200)
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  Y=X[:,13:].reshape(-1,3,125)[:,:,rng.permutation(125)]
  Y[:9601]+=rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[9601:]+=np.random.default_rng([1341,seed,i,round(h*10),round(d*1e5),10]).uniform(-1e-6,1e-6,Y[9601:].shape)
  result=observe(Y,h,row['estimate']) if row['B'] is not None and row['B']>0 else None
  assert (result is not None)==row['accepted']
  obs=np.full((56385,2),np.nan)
  if row['readable']:
   obs,ok=readout(result[3])
   assert ok and obs.shape==(56385,2)
   r=diff(obs)-1
   assert max(abs(abs(r).max()-row['individual']),abs(abs(r[:,0]-r[:,1]).max()-row['pair']))<1e-8
  if training:assert row['readout']
  for u in (site,obs):arrays.append((u[::2] if training else u).ravel())
 return digest,base64.b64encode(np.concatenate(arrays).astype('<f8')).decode()
from pathlib import Path
import hashlib,json
exec(Path('analyze.py').read_text().split('def run(')[0])
def space(g,X=None):
 eig,U=np.linalg.eigh((4*np.eye(125)-g)/8)
 ix=[np.where(abs(eig-l)<1e-9)[0] for l in np.unique(eig.round(11)) if l>1e-9]
 if X is None:chosen=[np.where(abs(eig-m*m)<1e-9)[0] for m in mass]
 else:
  energy=np.sum(((X-1)@U)**2,axis=0)
  chosen=sorted(ix,key=lambda j:float(energy[j].sum()),reverse=True)[:2]
 assert all(len(j)>0 for j in chosen)
 V=U[:,np.concatenate([np.where(abs(eig)<1e-9)[0]]+chosen)]
 return np.eye(125)-V@V.T
P=np.eye(125)-np.kron(np.ones((5,5))/5,np.eye(25))
R=space(truth)
trace=float(np.trace(R@P))
assert 0<trace<=100 and np.linalg.norm(R@proj)<1e-8
def infer(X,h):
 lam,B=continuous(X,h)
 if B is None or B<=0:return None,None,lam
 g,_,_,ok,_,_=solve(X,h,lam)
 if not ok:return None,None,lam
 D=space(g,X[:,1])
 residual=D@(X[0,1]-1)
 a=max(0.,float(residual@residual)-1e-12*np.trace(D)/3)
 return float((a/trace)**.5/(.0512*np.exp(-.125))),g,lam
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 data=json.loads(Path(name).read_text())['rows']
 rows=[]
 for i in range(2,5):
  x=data[10+2*i]
  h,d,seed=x['h'],x['dt'],x['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:2401,i,13:].reshape(-1,3,125)[:,:,perm]
  X+=rng.uniform(-1e-6,1e-6,X.shape)
  est,g,lam=infer(X,h)
  assert (lam is None and x['estimate'] is None) or abs(lam-x['estimate'])<1e-8
  if x['readout']:assert g is not None and np.array_equal(g,truth[np.ix_(perm,perm)])
  rows.append(dict(h=h,seed=seed,eps=x['eps'],estimate=est,trace=trace))
 return hashlib.sha256(a).hexdigest(),rows

def both(n):
 d,x=sample(n)
 h,y=run(n)
 assert d==h
 return d,x,y
print(json.dumps({n:both(n) for n in names},allow_nan=False))
