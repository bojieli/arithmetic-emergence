from pathlib import Path
from jobs import schedule
import math,csv
expected={'_'.join(map(str,job))+'.out':job for _,job in schedule()}
seen=set();rows=[];errs=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen;seen.add(f.name)
 n,_,d,h,w=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==804
 for i,(N,t,D,H,W,j,peak,net,amp,r,extra,upper,top,total) in enumerate(z):
  assert (N,t,D,H,W,j)==(n,5*(i//4),d,h,w,i%4)
  assert all(map(math.isfinite,z[i])) and 0<=top<=upper<=extra<=1
  assert abs(net)<=peak and (i<4 or peak>=z[i-4][6])
 if w==70:
  base=next(Path('../../round1270/refine/results').glob(f'*/{n}_1000_{d}_{h}.out'),None)
  if base:
   for i,l in enumerate(base.read_text().splitlines()):
    if i%4>1:continue
    v=float(l.split()[5]);a=z[(i//4+1)*80+i%4][6];errs.append(abs(a/v-1))
 for j in range(4):
  a=z[j::4]
  if w==70 and j>1:
   assert all(x[6:]==y[6:] for x,y in zip(a,z[j-2::4]));continue
  peak=a[-1][6]
  assert peak>0
  half=next(x[1] for x in a if x[6]>=.5*peak)
  ampl=max(a,key=lambda x:x[8]);radius=min(a,key=lambda x:x[9]);high=max(a,key=lambda x:x[11])
  rows.append(dict(n=n,dt=d,h=h,width=w,variant=j,peak=peak,half=half,amplification=ampl[8]/a[0][8],tamp=ampl[1],radius0=a[0][9],rmin=radius[9],trmin=radius[1],high=high[11],thigh=high[1],norm0=a[0][-1]))
print(len(seen),'of 48 batches',len(errs),'matching samples',max(errs,default=None))
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 for r in rows:
  if r['width']==70:print(r['n'],r['dt'],r['h'],r['variant'],'%.3g'%r['peak'],r['half'],round(r['amplification'],3),r['tamp'],round(r['rmin'],2),r['trmin'],'%.3g'%r['high'],r['thigh'])
