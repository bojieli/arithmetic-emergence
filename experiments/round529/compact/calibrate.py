import csv,numpy as np
from pathlib import Path
from collections import defaultdict
from run import jobs,name,profiles
from evaluate import field,t,r,w,d
rows=list(csv.DictReader(open('../../round511/shell/table.csv')))
for job in jobs():
 p,D,j,k,h,dt,T=job
 if k!='uniform' or not (Path('data')/name(job)).exists():continue
 def read(job):return np.load(Path('data')/name(job))
 a=read(job);ref=read(('a',0,0,'rest',h,dt,T))
 U=(a['phi'][t]-ref['phi'][t])@d/(ref['phi'][t]@d)*1e6
 G=w@field(a,0,64,1)*1e6
 print(p,h,dt,'scale error',U+1e6*profiles[p][1]/D)
 for R in (80,88,96):
    base=U-G[(r==R)][0]
    if p=='b':
        q=[float(z['residual']) for z in rows if z['kind']=='reverse' and z['tag']=='ab' and z['side']=='0' and z['R']==str(R) and z['N']=='64' and z['step']=='1' and z['dt']==str(dt) and z['h']==str(h)]
        print(R,'base, mean, sd',base,np.mean(q)-base,np.std(q))
