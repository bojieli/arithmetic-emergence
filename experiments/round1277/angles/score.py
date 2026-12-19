from jobs import schedule
from pathlib import Path
import csv,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 n,T,d,r=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==16
 for i,(N,D,R,j,b,angle,y,error,fixed,omit) in enumerate(z):
  assert (N,D,R,j,b,angle)==(n,d,r,8+i//4,[.625,1.25][(i//4)%2],1+4*(i%4))
  assert y>0 and all(math.isfinite(x) and x>=0 for x in z[i])
  rows.append(dict(n=n,dt=d,gap=r,j=j,b=b,angle16=angle,peak=y,error=error/y,fixed=fixed/y,omit=omit/y,passed=error/y<.05))
print(len(seen),'of',len(expected),'batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r,d in sorted({(x['gap'],x['dt']) for x in rows}):
  a=[x for x in rows if (x['gap'],x['dt'])==(r,d)]
  print(r,d,len(a),'worst',*[max(x[k] for x in a) for k in ('error','fixed','omit')])
 print('below 5% full, fixed phase, omit G',*[sum(x[k]<.05 for x in rows) for k in ('error','fixed','omit')],'of',len(rows))
