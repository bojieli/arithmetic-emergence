from jobs import schedule
from pathlib import Path
import csv,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==8
rows={};checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 n,T,d,h=expected[f.name]
 ref,=Path('../../round1309/late/results').glob(f'*/{n}_10000_{d}_{h}.out')
 old=ref.read_text().splitlines()
 lines=f.read_text().splitlines()
 assert len(lines)==600
 a=[]
 for k,line in enumerate(lines):
  *keys,v=map(float,line.split())
  assert keys==[n,100*(k//4+1),d,1,0,k%4]
  assert math.isfinite(v) and v>0 and (k<4 or v>=a[-4])
  a.append(v)
  if k<400 and k%4==0:checks.append(abs(v/float(old[k].split()[-1])-1))
 for i,m in enumerate([1,.98,.99,1.01]):
  z=a[i::4];key=(n,d,h,m)
  assert key not in rows
  rows[key]=dict(n=n,dt=d,h=h,m=m,peak=z[-1],first99=next(100*(j+1) for j,v in enumerate(z) if v>=.99*z[-1]),growth=z[-1]/z[99],relative=z[-1]/a[-4]/m**(n-2))
print(len(rows)//4,'of 8 batches',len(checks),'prefix checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,next(iter(rows.values())));w.writeheader();w.writerows(rows.values())
 for (n,d,h,m),r in sorted(rows.items()):
  print(r)
  for key in [(n,d*2,h,m),(n,d,h*2,m)]:
   if key in rows:
    q=rows[key];a=abs(q['peak']/r['peak']-1);b=abs(q['first99']-r['first99'])
    print(key,a,b,'flag',a>.1 or b>200)
assert max(checks,default=0)<1e-8
