import csv
from pathlib import Path
from collections import defaultdict
import numpy as np
groups=defaultdict(list)
for r in csv.DictReader(open('scores.csv')):
 if r['R']=='108' and r['N']=='64' and r['step']=='1':
    groups[r['source'],int(r['D']),float(r['dt']),float(r['h'])].append(r)
def rms(x):return np.sqrt(np.mean(np.asarray(x)**2))
def get(rows,k):return np.mean([float(row[k]) for row in rows])
inertial={}
for f in Path('../tide').glob('axis_*_2_0.05.npz'):
 _,p,D,M,*_=f.stem.split('_')
 with np.load(f) as q:
    inertial[p,int(D),int(M)-1]=q['net'][1]
records=[]
print('Case obs even odd L8 obs-L8 fraction_before after_even after_odd after_L8 dt-j0 h-j0')
for p in 'acd':
 for D in (220,260,300):
    r=groups[p,D,.05,2]
    if not r:continue
    y=get(r,'matched');k=get(r,'K')
    a=get(r,'even');b=get(r,'odd');u=inertial.get((p,D,8),np.nan)
    err=np.array([y,y-a,y-b,y-u])
    vals=[]
    for dt,h in [(.05,2),(.1,2),(.1,1.5)]:
        allrows=groups[p,D,dt,h]
        val=next((float(row['matched']) for row in allrows if row['j']=='0'),np.nan)
        vals.append(val)
    records.append(err)
    print(p,D,*np.round([y,a,b,u,y-u,*(-err/k),vals[0]-vals[1],vals[2]-vals[1]],7))
x=np.array(records)
print('rms raw, even, odd',np.sqrt(np.mean(x[:,:3]**2,axis=0)))
print('inertial n',np.sum(np.isfinite(x[:,3])),'rms',np.sqrt(np.nanmean(x[:,3]**2)))
print('error fraction of measured residual',np.min(x[:,1]/x[:,0]),np.max(x[:,1]/x[:,0]))
