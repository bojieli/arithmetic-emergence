from estimator import solve
import numpy as np,hashlib,sys,json
from pathlib import Path

def analyze(path,h,d,seed):
 raw=Path(path).read_bytes()
 a=np.frombuffer(raw,dtype='<f8').reshape(9601,5,513)
 assert np.isfinite(a).all()
 assert np.all(a[[0,-1],:,0]>0) and np.all(a[:,:,4]>0)
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 def diagnostics(q):
  inc=np.angle(q[1:]*q[:-1].conj())
  phase=np.unwrap(np.angle(q),axis=0)
  phase-=phase[:1].copy()
  shifts=(phase-phase[:,0:1])/(phase[-1,0]/4800)
  return abs(q)/abs(q[0]),inc,abs(shifts[:,:,0]-shifts[:,:,1])
 rawdiag=diagnostics(z)
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 forward=diagnostics((z-1j*v/np.array([.4156269377774534,.3594356706798569]))/2)
 scale=float(Path(path).name.split('_')[0])
 m=np.array([.4156269377774534,.3594356706798569])
 w=np.loadtxt('params.txt')[:2]
 omega=np.sqrt(m*m-(m*m-w*w)/scale**2).sum()
 J=np.arange(125);x=J//5%5;y=J//25;z=J%5
 modes=[]
 for k in range(5):
  mode=(np.sqrt(5)*((x+k)%5==0)-1)*np.exp(2j*np.pi*(z+k*y)/5)
  modes.append(mode/np.sqrt(np.mean(abs(mode)**2)))
 modes=np.stack(modes,axis=1)
 assert np.max(abs(modes.conj().T@modes/125-np.eye(5)))<1e-12
 waves=(a[:-1,:,388:]@modes.conj())/125
 win=np.hanning(len(waves))
 spectrum=np.fft.fft(waves*win[:,None,None],axis=0)
 mask=abs(abs(2*np.pi*np.fft.fftfreq(len(waves),.5))-omega)<.02
 power=(abs(spectrum[mask])**2).sum(axis=(0,2))/(len(waves)*(win@win))
 total=(abs(waves)**2).sum(axis=2).mean(axis=0)
 graph=np.zeros((125,125),bool)
 for i in range(125):
  y,x,k=i//25,i//5%5,i%5
  for j in [25*y+5*((x+1)%5)+k,25*((y+1)%5)+5*x+(k+x)%5]:
   graph[i,j]=graph[j,i]=True
 rows=[]
 for i,eps in enumerate([0,.001,.003,.006,.01]):
  amp,inc,_=forward
  phase=np.cumsum(inc,axis=0)
  age=(phase[2399:,i]-phase[2399,i])/(phase[2399,0]/1200)
  err=(age[2400:]-age[:-2400])/1200-1
  rates=np.abs(np.column_stack((err,err[:,0]-err[:,1]))).max(0)
  rng=np.random.default_rng([1298,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:,i,9:384].reshape(-1,3,125)[:,:,perm]
  traces={n:X+rng.uniform(-n,n,X.shape) for n in [1e-6,1e-5]}
  for w in range(4):
   sl=slice(2400*w,2400*(w+1)+1)
   retention=float(a[sl,i,2].min()/a[0,i,1])
   drift=float(abs(a[sl,i,4]/a[0,i,4]-1).max())
   def measure(diag):
    amp,inc,error=diag
    steps=inc[sl.start:sl.stop-1,i]
    return bool(amp[sl,i].min()>.05 and steps.min()>0 and steps.max()<np.pi),float(error[sl,i].max())
   readable,extra=measure(forward)
   rawread,rawerror=measure(rawdiag)
   physical=bool(readable and retention>=.5 and drift<.001 and extra<.05)

   for noise in [1e-6,1e-5]:
    g,b,refit,ok,gap,_=solve(traces[noise][sl],h)
    exact=bool(ok and np.array_equal(g,graph[np.ix_(perm,perm)]))
    speed=float(np.max(abs(np.sqrt(refit/.95)-1))) if ok else None
    inferred=bool(exact and np.ptp(refit)<=.05 and speed<.01)
    rows.append(dict(power=float(power[i]),total=float(total[i]),rate0=float(rates[0]),rate1=float(rates[1]),pair=float(rates[2]),window=w,h=h,dt=d,seed=seed,eps=eps,noise=noise,retention=retention,drift=drift,rawread=rawread,rawerror=rawerror,readable=readable,extra=extra,physical=physical,accepted=bool(ok),exact=exact,speed=speed,inferred=inferred,joint=physical and inferred,energy_error=float(abs(a[-1,i,0]/a[0,i,0]-1))))
  for j,noise in enumerate(traces):
   g,b,refit,ok,gap,_=solve(traces[noise],h)
   exact=bool(ok and np.array_equal(g,graph[np.ix_(perm,perm)]))
   speed=float(np.max(abs(np.sqrt(refit/.95)-1))) if ok else None
   for row in rows[-8+j::2]:
    row.update(pooled=bool(exact and np.ptp(refit)<=.05 and speed<.01),poolaccept=bool(ok),poolspeed=speed,poolgap=gap)
 return dict(sha256=hashlib.sha256(raw).hexdigest(),rows=rows)
if __name__=='__main__':
 print(json.dumps(analyze(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])),allow_nan=False))
