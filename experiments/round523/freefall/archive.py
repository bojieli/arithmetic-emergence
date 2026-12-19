import sys
odd="--odd" in sys.argv
import csv,numpy as np
from run import profiles, name
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
models={(r['tag'],int(r['D']),int(r['lo']),int(r['hi'])):float(r['net']) for r in csv.DictReader(open('../tide/windows_odd.csv' if odd else '../tide/windows.csv'))}
@lru_cache(None)
def correction(p,D,dt,lo,hi):
 path=lambda tag,d,k:Path('data')/name((tag,d,0,k,2,dt,1100))
 f=path(p,D,'uniform')
 if not f.exists():return np.nan
 with np.load(f) as a,np.load(path('b',0,'rest')) as b:
    ti=np.arange(lo,hi+1)
    s=lambda y:np.polyfit(ti,y[ti],1)[0]
    return 1e6*(s(a['phi']-b['phi'])/s(b['phi'])+profiles[p][1]/D)
data=defaultdict(list)
with open('archived_odd.csv' if odd else 'archived.csv','w') as out:
 c=csv.writer(out);c.writerow('receiver_source D j kind dt width start end obs G K raw prediction uniform_error matched residual'.split())
 for a in csv.DictReader(open('../../round509/distance/retarded.csv')):
    if a['side']!='1':continue
    p=a['p'][0];D=int(a['D']);dt=float(a['dt']);lo=int(a['start']);hi=int(a['end']);width=int(a['width'])
    E=correction(p,D,dt,lo,hi)
    pred=models[p,D,lo,hi]
    obs,G,K,y=[float(a[k])*1e6 for k in ['measured','retarded','kinetic','corrected']]
    res=y-E-pred
    c.writerow(['b'+p,D,a['j'],a['kind'],dt,width,lo,hi,obs,G,K,y,pred,E,y-E,res])
    data[p,D,a['kind'],dt,width,lo,hi].append([y,E,y-E,pred,res])
print('R509 B receiver. Raw, uniform error, matched, prediction, residual, SD')
for k,rows in sorted(data.items()):
 if k[4]==40:
    print(*k,*np.round(np.mean(rows,axis=0),5),round(np.std(rows,axis=0)[-1],5))
def rms(x):return np.sqrt(np.mean(np.array(x)**2))
for tag in ('pair','reverse'):
 for dt in (.05,.1):
    for window in [(450,600),(700,900),(700,1100),(900,1100)]:
        keys=[k for k in data if k[2:]==(tag,dt,40,*window)]
        x=np.array([np.mean(data[k],axis=0) for k in keys])
        z=np.array([np.std(data[k],axis=0)[-1] for k in keys])
        delta=max(abs(np.mean(data[k[:4]+(w,)+window],axis=0)[-1]-np.mean(data[k],axis=0)[-1]) for k in keys for w in (30,50))
        print('summary',tag,dt,*window,'mean RMS raw, matched, residual, max|res|, SD rms, aperture',*np.round([rms(x[:,0]),rms(x[:,2]),rms(x[:,-1]),max(abs(x[:,-1])),rms(z),delta],5))
