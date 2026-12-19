from evaluate import field,r,t,d,w
import numpy as np, csv
from pathlib import Path
from run import jobs,name,profiles
rows=[]
for job in jobs():
 p,D,j,kind,h,dt,T=job
 def read(D,j,kind):return np.load(Path('data')/name((p,D,j,kind,h,dt,T)))
 if not (Path('data')/name(job)).exists():continue
 a=read(D,j,kind)
 base=read(0,0,'rest')
 uni=read(D,0,'uniform') if D else base
 g=-2*profiles['a' if D==300 else 'c'][1]/D if D else 0.
 slope=lambda v:(v['phi'][t]-base['phi'][t])@d/(base['phi'][t]@d)
 me=slope(a)
 for N in [32,64]:
    for step in [1,2]:
        f=w@field(a,0,N,step)
        iso=w@field(base,0,N,step)
        un=w@field(uni,0,N,step)
        live=w@a['mean'][t]
        if kind=='source':
            me=live
            iso=un*0
        for k,R in enumerate(r):
            rows.append([D,j,kind,h,dt,N,step,R,*[1e6*x for x in (me,f[k],me-f[k],me-f[k]+iso[k],me-f[k]+un[k]-g,me-f[k]+un[k]-slope(uni),slope(uni)-g)],float(a['sym'])])
with open('out.csv','w') as out:
 c=csv.writer(out);c.writerow('D j kind h dt N step R measured incoming raw isolated uniform_ext uniform_ref uniform_err parity'.split())
 c.writerows(rows)
for row in rows:
 if row[5:8]==[64,1,108]:
    print(*row[:5],*['%.4f'%x for x in row[8:-1]],'%.2g'%row[-1])
