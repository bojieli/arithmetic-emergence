from jobs import schedule
from pathlib import Path
import csv, math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
data={}
controls=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 n,T,d,s=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==4
 for i,(N,t,D,S,a,p,v) in enumerate(z):
  assert (N,t,D,S,a)==(n,T,d,s,32<<i) and p>0 and all(map(math.isfinite,z[i]))
 data[n,d,s]=[r[-1] for r in z]
 ref=next(Path('../../round1267/scale/results').glob(f'*/{n}_100_{d}_1.out'),None)
 if ref:
  for line in ref.read_text().splitlines():
   _,_,_,_,mode,j,val=map(float,line.split())
   if mode==0 and j in (10,12,14):
    controls.append(abs(math.log10(val)-data[n,d,s][int(j-10)//2]))
print(len(seen),'of',len(expected),'batches, control comparisons',len(controls),'max log10 difference',max(controls,default=None))
rows=[]
for (n,d,s),x in sorted(data.items()):
 if s!=.008 or (n,d,.012) not in data:continue
 delta=max(abs(a-b) for a,b in zip(x,data[n,d,.012]))
 slopes=[(a-b)/math.log10(2) for a,b in zip(x,x[1:])]
 rows.append(dict(n=n,dt=d,scale_error=delta,log32=x[0],log64=x[1],log128=x[2],log256=x[3],p32=slopes[0],p64=slopes[1],p128=slopes[2],residual=slopes[1]-n+2))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('scale max',max(r['scale_error'] for r in rows),'flags',sum(r['scale_error']>1e-5 for r in rows),'control flags',sum(x>1e-5 for x in controls))
 for r in rows:
  print('{n} {dt} log64 {log64:.4f} p64 {p64:.5f} residual {residual:.5f} p128 {p128:.5f}'.format(**r),'FAIL' if r['dt']<=.00625 and abs(r['residual'])>.1 else '')
