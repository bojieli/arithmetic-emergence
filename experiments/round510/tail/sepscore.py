from sep_rate import *
from sep import jobs
for job in jobs():
 p,D,j,kind,h,dt,T=job
 if j or not D:continue
 js=[(p,D,j,kind,h,dt,T) for j in (0,1,2,-2,-1)]
 if not all(Path(name(job)).exists() for job in js):continue
 a=[];rateset=[]
 for job in js:
    z,W=read(job)
    q=np.argmin(abs(z+D/2))
    a.append(W[:,q,0])
    rateset.append([[row[20]*1e6,row[21]] for row in rates(job,40) if row[9]==900])
 a=np.array(a)
 dev=np.max(abs(a-a[0]),axis=0)/abs(a[0])
 arrival=lambda eps:int(next(iter(np.where(dev>eps)[0]),-1))
 print(D,h,dt,kind,'arrival>0,1e-12,1e-9,1e-6,1e-4',*[arrival(e) for e in (0,1e-12,1e-9,1e-6,1e-4)],'maxbefore',dev[:D-100].max(),flush=True)
 r=np.array(rateset)
 for side in (0,1):
    print('side',side,'mean, SD ppm, ratio, SD',r[:,side,0].mean(),r[:,side,0].std(),r[:,side,1].mean(),r[:,side,1].std())
