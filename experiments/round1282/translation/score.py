import csv,math
from pathlib import Path
from jobs import schedule
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
rows=[]
checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 s,h,d,l,F,seed=expected[f.name]
 z=[list(map(float,line.split())) for line in f.read_text().splitlines()]
 assert len(z)==401
 for i,x in enumerate(z):
  assert len(x)==18 and x[0]==12*i and all(map(math.isfinite,x))
 ref=next(Path('../../round1281/extended/results').glob('*/'+f.name),None)
 if ref:
  base=[list(map(float,line.split())) for line in ref.read_text().splitlines()]
  assert len(base)==len(z)
  for x,y in zip(z,base):
   checks.extend(abs(x[2+4*k+j]/y[2+2*k+j]-1) for k in range(4) for j in (0,1))
 for k in range(4):
  j=2+4*k
  peak=max(z,key=lambda x:x[j+1])
  val=z[0][j]
  assert all(x[j]>=x[j+1]>0 and x[j+3]>0 and x[j+2]**2<=x[j+1]*x[j+3] for x in z)
  residual=lambda x:math.sqrt((x[j+1]-x[j+2]**2/x[j+3])/val)
  rows.append(dict(seed=seed,index=k,h=h,dt=d,raw=math.sqrt(peak[j+1]/val),time=peak[0],fraction=peak[j+2]**2/(peak[j+1]*peak[j+3]),at_peak=residual(peak),residual=max(map(residual,z)),final_shift=z[-1][j+2]/z[-1][j+3]))
print(len(seen),'of',len(expected),'batches',len(checks),'raw checks max relative',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h,d in sorted({(x['h'],x['dt']) for x in rows}):
  a=[x for x in rows if (x['h'],x['dt'])==(h,d)]
  g=[x for x in a if x['raw']>2]
  print(h,d,len(a),'raw flags',len(g),'fraction >=.75',sum(x['fraction']>=.75 for x in g),'residual flags',sum(x['residual']>2 for x in a),'max raw',max(x['raw'] for x in a),'max residual',max(x['residual'] for x in a),'min fraction among flags',min((x['fraction'] for x in g),default=None))
