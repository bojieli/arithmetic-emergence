from measure import *
from pathlib import Path
import csv,json
rows=[];checks=[]
for f in sorted(Path('../../round1295/rotation/results').glob('*/*.out')):
 a=np.fromfile(f,dtype='<f8').reshape(9601,12)
 q=a[:,0:4:2]+1j*a[:,1:4:2]
 v=a[8:-8,8::2]+1j*a[8:-8,9::2]
 z,p=measure(q,v);u,r=measure(q,velocity(q))
 checks.append((abs(z-u).max()/abs(z[0]).min(),abs(diff(p)/diff(r)-1).max()*1e6))
print(len(checks),'direct checks, worst normalized signal and 1200-unit rate error ppm',np.max(checks,axis=0))
for f in sorted(Path('results').glob('*/*.out')):
 _,h,d,_,_,seed=f.stem.split('_')
 for i,t,pair,lap,mean,rem,closure in json.loads(f.read_text()):
  rows.append(dict(h=float(h),dt=float(d),seed=int(seed),eps=[0,.001,.003,.01][i],start=t,pair=pair,lap=lap,mean=mean,residual=rem,closure=closure))
print(len(rows)//2,'of 72 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted(set((x['h'],x['dt'],x['eps']) for x in rows)):
  a=[r for r in rows if (r['h'],r['dt'],r['eps'])==key]
  print(key,len(a),'ranges pair, curvature, mean, remaining, closure ppm',*[tuple(round(fn(r[k] for r in a),3) for fn in (min,max)) for k in ('pair','lap','mean','residual','closure')])
 assert max(r['closure'] for r in rows)<10
