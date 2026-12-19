from hold import *
from travel import estimate
from analyze import get,np,write
def crossing(t,d,level):
 idx=np.nonzero(d<=level)[0]
 if not len(idx):return np.nan
 i=idx[0];return t[i-1]+(level-d[i-1])/(d[i]-d[i-1])*(t[i]-t[i-1])
def score(pair):
 R,N,M,T,a,h,reuse=pair
 name=key(R,N,a,h);ref='isol'+str(R) if reuse else key(R,M,a,h)
 t=np.arange(0,T+.01,2 if R<=24 else 4)
 m,A,B=np.fromfile(f'profile{R}.bin',count=3)
 level=-3*m*A*a*a/(4*np.pi*N)
 onset=(t>=N-2*R)&(t<=min(N+3*R,np.sqrt(2)*N-3*R))
 assert t[-1]>=min(N+3*R,np.sqrt(2)*N-3*R) and t[onset].max()<=M-4.5*R
 result=dict(name=name,R=R,N=N,M=M,a=a,h=h,ref=ref,level=level)
 data=Path(name+'.json').exists() and Path(ref+'.json').exists()
 if data:
  cfg,u,x,m,A0,B=get(name);cfg,v,y,*_=get(ref);n=len(t)
  assert np.array_equal(t,x['t'][:n]) and np.array_equal(t,y['t'][:n])
  d=x['s'][:n]-y['s'][:n];phi=x['phase'][:n]-y['phase'][:n]
  result['delay']=crossing(t,d,level)-N
  result['pre']=max(abs(d[t<N-4.5*R]))
  result['Eerr']=max(abs(x['energy_err']))
  result['Eerr_ref']=max(abs(y['energy_err'][:n]))
  result['coh']=min(x['coherent'][onset])
 models=estimate(R,N,t,.5,amp=a,extra=True)
 for title,(mid,w,p) in zip(['vac','first','inv','half'],models):
  result[title]=crossing(t,w,level)-N
  result[title+'0']=mid
  if data:
   result[title+'err']=result[title]-result['delay']
   result[title+'rms']=np.sqrt(np.mean((w[onset]-d[onset])**2))
   result[title+'phase']=np.sqrt(np.mean((p[onset]-phi[onset])**2))
 return result
rows=[score(p) for p in pairs]
for row in rows:print(row['name'],*['%.6g'%row.get(k,np.nan) for k in ['first','delay','firsterr','vacrms','firstrms','halfrms','vacphase','firstphase','pre']])
write(rows,'holdmetrics.csv')
