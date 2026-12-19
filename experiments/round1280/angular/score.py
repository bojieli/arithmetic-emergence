from jobs import schedule
from pathlib import Path
import math,csv
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
rows=[]
control=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 s,h,d,l,F=expected[f.name]
 z=[list(map(float,line.split())) for line in f.read_text().splitlines()]
 assert len(z)==1+int(64*s*s)
 for i,x in enumerate(z):
  assert len(x)==10 and x[0]==12*i and all(map(math.isfinite,x))
  assert all(x[k]>=x[k+1]>=0 and x[k]>0 for k in range(2,10,2))
 q=round(h/d)
 ref=Path(f'../../round1278/clock/{h}_{q}_768_0.08_{F}.csv' if s==1 else f'../../round1279/dilate/{s}_{h}_{q}_{F}.csv')
 if ref.exists():
  a=list(csv.DictReader(ref.open()))[::24]
  assert len(a)==len(z)
  control.extend(abs(x[1]-float(y['charge']))/z[0][1] for x,y in zip(z,a))
 for k,name in enumerate(['ordinary','central','both','mean']):
  i=2+2*k
  peak=max(z,key=lambda x:x[i])
  rows.append(dict(s=s,h=h,dt=d,ell=l,full=F,mode=name,peak=math.sqrt(peak[i]/z[0][i]),time=peak[0],final=math.sqrt(z[-1][i]/z[0][i]),inner_final=math.sqrt(z[-1][i+1]/z[0][i]),variation=max(abs(x[i]/z[0][i]-1) for x in z)))
print(len(seen),'of',len(expected),'batches',len(control),'charge samples max normalized difference',max(control,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('free max variation',max((r['variation'] for r in rows if not r['full']),default=None))
 full=[r for r in rows if r['full']]
 for s,l in sorted({(r['s'],r['ell']) for r in full}):
  for mode in ['ordinary','central','both','mean']:
   g=[r for r in full if (r['s'],r['ell'],r['mode'])==(s,l,mode)]
   g.sort(key=lambda r:(-r['h'],-r['dt']))
   if len(g)!=3:continue
   change=max(abs(g[i]['peak']/g[i+1]['peak']-1) for i in range(2))
   print(s,l,mode,*[round(r['peak'],5) for r in g],'change',round(change,5),'fine final',round(g[-1]['final'],4),'inner',round(g[-1]['inner_final'],4),'FLAG' if change>.05 or max(r['peak'] for r in g)>2 else '')
