from jobs import schedule
from pathlib import Path
import csv,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows={};checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 n,T,d,h=expected[f.name]
 assert (n,d,h) not in rows
 lines=f.read_text().splitlines()
 assert len(lines)==400
 a=[]
 for k,line in enumerate(lines):
  *keys,v=map(float,line.split())
  assert keys==[n,100*(k//4+1),d,1,0,[0,2,12,14][k%4]]
  assert math.isfinite(v) and v>1e-285 and (k<4 or v>=a[-4])
  a.append(v)
 if d==.025 and h==1:
  ref,=Path('../../round1267/scale/results').glob(f'*/{n}_10000_0.025_1.out')
  old=ref.read_text().splitlines()
  checks.extend(abs(a[4*k+i]/float(old[96*k+j].split()[-1])-1) for k in range(100) for i,j in enumerate([0,2,12,14]))
 first=next((k+1)*100 for k,v in enumerate(a[::4]) if v>=.99*a[-4])
 rows[n,d,h]=dict(n=n,dt=d,h=h,peak=a[-4],first99=first,ratio=a[-4]/a[36],strong=math.log2(a[-4]/a[-3]),weak=math.log2(a[-2]/a[-1]))
print(len(rows),'of 24 batches, overlap values',len(checks),'max error',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,next(iter(rows.values())));w.writeheader();w.writerows(rows.values())
 for (n,d,h),r in sorted(rows.items()):
  print(r,'weak flag',abs(r['weak']-(n-2))>.02)
  for other in [(n,d*2,h),(n,d,h*2)]:
   if other in rows:
    q=rows[other]
    change=abs(q['peak']/r['peak']-1);offset=abs(q['first99']-r['first99'])
    print('compare',other,change,offset,'flag',change>.1 or offset>200)
 assert max(checks,default=0)<1e-10
