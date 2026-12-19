from score import *
import scipy.ndimage as ndi
def sample(z,W,x):
 t=np.arange(len(W));s=CubicSpline(z,W,axis=1);k=np.clip(np.searchsorted(z,x)-1,0,len(z)-2)
 a,b,c,d=s.c[:,k,t];r=x-z[k];return ((a*r+b)*r+c)*r+d
def calc(p,h,dt,kind):
 jobs=[(p,220,j,kind,h,dt,1100) for j in (0,1,2,-2,-1)]
 if not all(Path(name(job)).exists() for job in jobs):return
 x=[];y=[];U=[];Z=[];M=[]
 for job in jobs:
  x.append(observe(job,-1,40)[0]);y.append(observe(job,1,40)[0])
  z,W=read(job)
  Z.append(W[:,:,0]);M.append(np.load(name(job))['mean'])
 x,y=np.array(x),np.array(y)
 X=x.mean(0);Y=y.mean(0);t=np.arange(len(X))
 a=np.array([sample(z,w,q) for w,q in zip(Z,x)])
 b=np.array([sample(z,w,X) for w in Z])
 m=np.array([sample(z,w,q) for w,q in zip(M,x)])
 s=t>=900;w=np.polyfit(t[s],reference(p[0],h,dt,1100)[s],1)[0]
 Q=np.exp(4j*np.pi*np.arange(5)/5)[:,None]
 def rates(A):
  ang=np.unwrap(np.angle(A),axis=1)
  v=np.polyfit(t[s],ang[:,s].T,1)[0]/w
  return (v-v.mean())*1e6
 obs=rates(a);fixed=rates(b)
 V=savgol_filter(Y,41,3,deriv=1)
 rho=1-profiles[p[0]][1]/(Y-X)
 gamma=(1-V**2)**(-.5)
 tau=cumulative_trapezoid(rho/gamma,t,initial=0)
 zr,wr=read(('bb',0,0,'rest',h,dt,1100))
 R=(Y-X)*rho*gamma
 T=tau+rho*gamma*V*(Y-X)
 # Bound the null to the archived aperture. Only t>=900 is measured.
 assert np.max(R[s])<=zr[-1] and np.max(T[s])<=1100
 tail=rho*ndi.map_coordinates(wr[:,:,0],[T,(zr[-1]-R)/h],order=3)
 base=profiles['b'][0](R)[:,0,0,:]@np.exp(4j*np.pi*np.arange(5)/5)
 native=rho*base*np.exp(.407j*T)
 if kind=='reverse':tail=tail.conj();native=native.conj()
 null=rates(b.mean(0)+Q*tail);static=rates(b.mean(0)+Q*native)
 rms=lambda q:np.mean(abs(q)**2)**.5
 print(p,h,dt,kind,'phaseSDppm, fixedSD, trackingDiff, isolatedSD, nativeSD, residualSD, maxIsolatedRatio, meanFieldSDppm, modulusSDppm, positionSD',*[f'{r:.6g}' for r in (obs.std(),fixed.std(),(obs-fixed).std(),null.std(),static.std(),(obs-null).std(),max(abs(tail[s]/b.mean(0)[s])),rms(m[:,s].std(0))*1e6,rms(abs(a[:,s]).std(0)/abs(a[:,s]).mean(0))*1e6,rms(x[:,s].std(0)))],flush=True)
for p in ('ab','cb','db'):
 for kind in ('pair','reverse'):calc(p,2,.1,kind)
for h,dt in [(2,.05),(1.5,.1)]:calc('ab',h,dt,'pair')
