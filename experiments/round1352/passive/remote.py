import json,hashlib,re
from pathlib import Path
def column(g):
 e,U=np.linalg.eigh((4*np.eye(125)-g.astype(float))/8)
 select=abs(e-e[1])<1e-9
 c=U[:,select]@U[0,select]
 return np.sort(c/c[0])
truth=np.zeros((125,125),bool)
for k in ['nx','px','ny','py']:
 idx=np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',').astype(int)
 truth[np.arange(125),idx]=True
reference=column(truth)
def run(name):
 _,h,d,case,_,seed=Path(name).stem.split('_')
 h=float(h);d=float(d);seed=int(seed)
 source=Path.cwd().name
 size=513 if source=='ae1316' else 389
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r').reshape(-1,5,size)
 rows=[]
 for i in [0,3]:
  rng=np.random.default_rng([1298,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:9601,i,9:384].reshape(-1,3,125)[:,:,perm]
  for noise in [1e-6,1e-5]:
   x=X+rng.uniform(-noise,noise,X.shape)
   for t in [150,300,600,1200]:
    trace=x[:2*t+1]
    lam,B=continuous(trace,h)
    for known in [True,False]:
     strength=1. if known else lam
     ok=False;err=None;exact=False;speed=None;gap=None
     if strength is not None:
      g,_,b,ok,gap,_=solve(trace,h,strength)
      if ok:
       exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
       speed=float(np.max(abs(np.sqrt(b/.95)-1)))
       err=float(np.max(abs(column(g)-reference)))
     hit=bool(ok and exact and speed<.01 and np.ptp(b)<=.05 and err<1e-8 and (known or (B is not None and B>0 and abs(np.sqrt(B/.95)-1)<.01 and abs(lam-1)<.01)))
     rows.append(dict(h=h,dt=d,seed=seed,case=int(case),eps=.006 if i else 0,noise=noise,t=t,known=known,lam=lam,B=B,accepted=bool(ok),exact=exact,band=err,speed=speed,gap=gap,hit=hit))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({name:run(name) for name in names},allow_nan=False))
