from jobs import schedule
from pathlib import Path
from statistics import median
import csv,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
tr={};checks=[];powers=[];rows=[]
def norm(x):return max(map(abs,x))
for f in sorted(Path('results').glob('*/*.out')):
 n,T,d,s=expected[f.name]
 lines=f.read_text().splitlines()
 assert len(lines)==40 and (n,d,s) not in tr
 a=tr[n,d,s]={}
 if d==.0125:
  ref,=Path('../../round1312/crossover/results').glob('*/'+f.name)
  old=ref.read_text().splitlines()
 for i,line in enumerate(lines):
  *keys,p,y,q,c=map(float,line.split())
  t=100*(1+i//4);j=8+i%4//2;k=(-1)**i
  assert keys==[n,t,d,s,2,6,j,k] and 0<q and abs(y)<=p and math.isfinite(p+c)
  a[j,k,t]=(y,y+c,p)
  if d==.0125:
   *b,P,Y,Q=map(float,old[96*(i//4)+36+i%4].split())
   assert b==keys and q==Q
   checks.extend([abs(p-P)/P,abs(y-Y)/P])
 for k in [1,-1]:powers.append(math.log2(a[8,k,T][2]/a[9,k,T][2]))
print(len(tr),'of 24 batches, overlap',len(checks),max(checks,default=None),'power flags',sum(abs(p-7)>.1 for p in powers))
for (n,d,s),a in sorted(tr.items()):
 if (n,d*2,s) not in tr:continue
 for j in [8,9]:
  for kind,(u,v) in dict(positive=(1,0),negative=(0,1),even=(.5,.5),odd=(.5,-.5)).items():
   def series(b,i):return [u*b[j,1,t][i]+v*b[j,-1,t][i] for t in range(100,1001,100)]
   def err(x,y):return norm([r-l for l,r in zip(x,y)])/norm(y)
   R,H=[err(series(tr[n,2*d,s],i),series(a,i)) for i in [0,1]]
   rows.append(dict(n=n,dt=d,seed=s,j=j,kind=kind,right=R,trapezoid=H,boundary=err(series(a,0),series(a,1))))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for n,d in sorted({(x['n'],x['dt']) for x in rows}):
  g=[x for x in rows if (x['n'],x['dt'])==(n,d) and x['kind'] in ('positive','negative')]
  print(n,d,len(g),'median right, trapezoid, boundary',*[median(x[k] for x in g) for k in ('right','trapezoid','boundary')],'flags',sum(x['trapezoid']>.1 for x in g))
assert max(checks,default=0)<1e-8
