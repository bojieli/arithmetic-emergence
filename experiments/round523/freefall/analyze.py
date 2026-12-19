from refine import fine
from run import jobs,profiles,name
from evaluate import d,t,r,w,field
import numpy as np,csv
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
def predicted(file):
 out={}
 for l in Path(file).read_text().splitlines():
    if ' corrected [' not in l:continue
    p=l.split()
    if p[13]=='True':continue
    out[p[7],int(p[8])]=dict(zip([0,100,108,112],[float(p[p.index('uncorrected')+1]),*np.fromstring(l.split(' corrected [')[1].split(']')[0],sep=' ')]))
 return out
even=predicted('predictions.txt')
odd=predicted('../tide/odd.txt')
@lru_cache(None)
def get(job):
 with np.load(Path('data')/name(job)) as z:return dict(z)
groups=defaultdict(list)
referr={}
details=[]
for job in [*jobs(),*fine()]:
 p,D,j,kind,h,dt,T=job
 if kind=='rest' or not (Path('data')/name(job)).exists():continue
 rest=get(('b',0,0,'rest',h,dt,T))
 uni=get((p,D,0,'uniform',h,dt,T))
 rate=rest['phi'][t]@d
 scale=-profiles[p][1]/D
 err=(uni['phi'][t]-rest['phi'][t])@d/rate-scale
 if h==2:referr[p,D,dt]=err*1e6
 if kind!='reverse':continue
 a=get(job)
 v=a['v'][t]
 obs=(a['phi'][t]-rest['phi'][t])@d/rate
 gamma=np.sqrt(1-v*v)
 for N in [32,64]:
    for step in (1,2):
        g=field(a,0,N,step)
        G=w@g
        K=w@((gamma-1)[:,None]*(1+g))
        U=w@field(uni,0,N,step)
        B=w@field(rest,0,N,step)
        for k,R in enumerate(r):
            if R not in (100,108,112):continue
            raw=obs-G[k]-K[k]
            iso=raw+B[k]
            value=raw-err-scale+U[k]
            pred=even[p,D][R]
            more=odd.get((p,D),{}).get(R,np.nan)
            vals=np.array([*[i*1e6 for i in [obs,G[k],K[k],raw,iso,err,value]],pred,value*1e6-pred,more,value*1e6-more])
            details.append([p,D,j,h,dt,N,step,R,*vals])
            groups[p,D,h,dt,N,step,R].append(vals)
with open('scores.csv','w') as fp:
 c=csv.writer(fp);c.writerow('source D j h dt N step R obs field K raw isolated uniform_error matched even delta odd delta_odd'.split());c.writerows(details)
print('source D h dt n obs field K raw isolated uniform_error matched even delta odd delta_odd sd max_radius_sensitivity max_predicted_residual_change numerical')
for key in sorted(groups):
 if key[4:]!=(64,1,108):continue
 a=np.array(groups[key])
 m=a.mean(0)
 delta=lambda s:np.mean(groups[key[:4]+s],axis=0)-m
 var=lambda ix:max(abs(delta((64,1,u))[ix]) for u in (100,112))
 print(*key[:4],len(a),*['%.5f'%x for x in [*m,a[:,6].std(),var(6),var(8),max(abs(delta(k)[6]) for k in [(32,1,108),(64,2,108)])]])