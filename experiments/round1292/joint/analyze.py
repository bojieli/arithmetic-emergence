from estimator import solve
import numpy as np,hashlib,sys,json
from pathlib import Path

def analyze(path,h,d,seed):
 raw=Path(path).read_bytes()
 a=np.frombuffer(raw,dtype='<f8').reshape(2401,5,384)
 assert np.isfinite(a).all()
 assert np.all(a[[0,-1],:,0]>0) and np.all(a[:,:,4]>0)
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 inc=np.angle(z[1:]*z[:-1].conj())
 good=(np.min(abs(z)/abs(z[0]),axis=(0,2))>.05)&(inc.min(axis=(0,2))>0)&(inc.max(axis=(0,2))<np.pi)
 phases=np.unwrap(np.angle(z),axis=0)
 rates=(phases[-1,0]-phases[0,0])/1200
 shifts=(phases-phases[:,0:1])/rates
 graph=np.zeros((125,125),bool)
 for i in range(125):
  y,x,k=i//25,i//5%5,i%5
  for j in [25*y+5*((x+1)%5)+k,25*((y+1)%5)+5*x+(k+x)%5]:
   graph[i,j]=graph[j,i]=True
 rows=[]
 for i,eps in enumerate([0,.001,.003,.01,.03]):
  retention=float(a[:,i,2].min()/a[0,i,1])
  drift=float(abs(a[:,i,4]/a[0,i,4]-1).max())
  extra=float(abs(shifts[:,i,0]-shifts[:,i,1]).max())
  physical=bool(good[i] and retention>=.5 and drift<.001 and extra<.05)
  rng=np.random.default_rng([1292,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:,i,9:].reshape(-1,3,125)[:,:,perm]
  for noise in [1e-6,1e-5]:
   g,b,refit,ok,gap,_=solve(X+rng.uniform(-noise,noise,X.shape),h)
   exact=bool(ok and np.array_equal(g,graph[np.ix_(perm,perm)]))
   speed=float(np.max(abs(np.sqrt(refit/.95)-1))) if ok else None
   inferred=bool(exact and np.ptp(refit)<=.05 and speed<.01)
   rows.append(dict(h=h,dt=d,seed=seed,eps=eps,noise=noise,retention=retention,drift=drift,readable=bool(good[i]),extra=extra,physical=physical,accepted=bool(ok),exact=exact,speed=speed,inferred=inferred,joint=physical and inferred,energy_error=float(abs(a[-1,i,0]/a[0,i,0]-1))))
 return dict(sha256=hashlib.sha256(raw).hexdigest(),rows=rows)
if __name__=='__main__':
 print(json.dumps(analyze(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])),allow_nan=False))
