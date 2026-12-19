from score import *
def calc(p,h,dt,kind):
 jobs=[(p,220,j,kind,h,dt,1100) for j in (0,1,2,-2,-1)]
 if not all(Path(name(job)).exists() for job in jobs):return
 z,W=read(jobs[0]);i=np.argmin(abs(z+110))
 a=np.array([read(job)[1][:,i,0] for job in jobs])
 spec=np.fft.fft(a/a.mean(0)-1,axis=0)/5
 y=np.abs(spec)*1e6
 for k in (1,2,3,4):
  times=[next(iter(np.where(y[k]>cut)[0]),-1) for cut in (.1,1,10,100,1000)]
  print(p,kind,h,dt,k,times,'max',np.round([y[k,s:e].max() for s,e in [(0,150),(150,220),(220,300),(300,450),(450,700),(700,1101)]],3))
for p in ('ab','cb','db','aa'):
 for kind in ('pair','reverse'):calc(p,2,.1,kind)
for h,dt in [(2,.05),(1.5,.1)]:calc('ab',h,dt,'pair')
