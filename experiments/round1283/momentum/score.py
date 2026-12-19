from jobs import schedule
from pathlib import Path
import math,csv
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
rows=[]
def read(f,width):
 z=[list(map(float,line.split())) for line in f.read_text().splitlines()]
 assert len(z)==401
 for i,x in enumerate(z):
  assert len(x)==width and x[0]==12*i and all(map(math.isfinite,x))
 return z
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 s,h,d,l,F,seed=expected[f.name]
 z=read(f,22)
 ref=read(next(Path('../../round1282/translation/results').glob('*/'+f.name)),18)
 for k in range(4):
  j=2+5*k
  i=2+4*k
  val=ref[0][i]
  assert all(x[j]>=x[j+1]>0 and x[j+3]>0 and x[j+2]**2<=x[j+1]*x[j+3] for x in z)
  assert abs(z[0][j+4])<1e-10 and z[0][j]>0
  before=math.sqrt(max(x[i+1] for x in ref)/val)
  after=math.sqrt(max(x[j+1] for x in z)/val)
  residual=max(math.sqrt((x[j+1]-x[j+2]**2/x[j+3])/val) for x in z)
  rows.append(dict(seed=seed,index=k,h=h,dt=d,before=before,after=after,corrected_norm=after*math.sqrt(val/z[0][j]),residual=residual,launch=abs(z[0][j+4]),maxP=max(abs(x[j+4]) for x in z)))
print(len(seen),'of',len(expected),'batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h,d in sorted({(x['h'],x['dt']) for x in rows}):
  a=[x for x in rows if (x['h'],x['dt'])==(h,d)]
  g=[x for x in a if x['before']>2]
  print(h,d,len(a),'rescued',sum(x['after']<2 for x in g),'of',len(g),'now >2',sum(x['after']>2 for x in a),'max after,corrected,residual,launch,P',*[max(x[k] for x in a) for k in ('after','corrected_norm','residual','launch','maxP')])
