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
 if B is None or B<=0:return None,None,lam,None
 g,_,_,ok,_,_=solve(X,h,lam)
 if not ok:return None,None,lam,None
 D=space(g,X[:,1])
 residual=D@(X[0,1]-1)
 a=max(0.,float(residual@residual)-1e-12*np.trace(D)/3)
 powers=np.sum(((X[0]-1)@D.T)**2,axis=1)-1e-12*np.trace(D)/3
 ratio=None
 if powers.min()>0 and powers[0]>powers[2]:
  width=np.sqrt(40*h/np.log(powers[0]/powers[2]))
  ratio=float(width/(20*np.sqrt(B/.95)))
 return float((a/trace)**.5/(.0512*np.exp(-.125))),g,lam,ratio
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
  est,g,lam,ratio=infer(X,h)
  assert (lam is None and x['estimate'] is None) or abs(lam-x['estimate'])<1e-8
  if x['readout']:assert g is not None and np.array_equal(g,truth[np.ix_(perm,perm)])
  rows.append(dict(h=h,seed=seed,eps=x['eps'],estimate=est,trace=trace,ratio=ratio))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
