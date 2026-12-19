from broad import cuts
from supplement import more
from plan import extra
from run import *
from evaluate import field,t,r,w,d
from collections import defaultdict
import csv
groups=defaultdict(list)
out=open('scores.csv','w')
writer=csv.writer(out)
writer.writerow('partner j kind h dt R N step rate G K iso matched uniform_scale_error'.split())
def score(job):
 p,D,j,k,h,dt,T=job
 if not (Path('data')/name(job)).exists():return
 read=lambda key:np.load(Path('data')/name(key))
 ref=read(('a',0,0,'rest',h,dt,T))
 ctrl=read((p,D,0,'flat' if k in ('mirror','cut') else 'uniform',h,dt,T))
 a=read(job)
 rate=ref['phi'][t]@d
 v=a['v'][t]
 m=(a['phi'][t]-ref['phi'][t])@d/rate
 u=(ctrl['phi'][t]-ref['phi'][t])@d/rate
 error=u+profiles[p][1]/D*(2 if k in ('mirror','cut') else 1)
 for N,step in [(64,1),(32,1),(64,2)]:
    g=field(a,0,N,step)
    G=w@g
    K=w@((1+g)*(np.sqrt(1-v*v)-1)[:,None])
    B=w@field(ref,0,N,step);U=w@field(ctrl,0,N,step)
    for i,R in enumerate(r):
        if R not in [80,88,96]:continue
        y=np.array([m,G[i],K[i],m-G[i]-K[i]+B[i],m-G[i]-K[i]-u+U[i],error])*1e6
        writer.writerow([p,j,k,h,dt,R,N,step,*y])
        groups[p,k,h,dt,R,N,step].append(y)
for job in [*filter(lambda q:q[3]=='cut',cuts()),*filter(lambda q:q[3] in ("rad","reverse"),more()),*filter(lambda q:q[3]!='flat',extra()),('b',220,0,'reverse',2,.05,1100)]:score(job)
out.close()
print('p kind h dt n obs G K isolated matched error matchedSD R80 R96 N32-64 step2-1')
for key,arr in sorted(groups.items()):
 if key[4:]!=(88,64,1):continue
 vals=np.mean(arr,axis=0)
 value=lambda z:np.mean(groups[key[:4]+z],axis=0)[4]
 print(*key[:4],len(arr),*np.round([*vals,np.std(arr,axis=0)[4],value((80,64,1)),value((96,64,1)),value((88,32,1))-vals[4],value((88,64,2))-vals[4]],6))
