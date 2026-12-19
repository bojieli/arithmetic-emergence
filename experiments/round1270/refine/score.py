from jobs import schedule
from pathlib import Path
import csv,math
obs={};controls=[];expected={f'{n}_{t}_{d}_{h}.out':(n,d,h) for r,(n,t,d,h) in schedule()}
for f in sorted(Path('results').glob('*/*.out')):
 n,d,h=expected[f.name]
 rows=f.read_text().splitlines()
 assert len(rows)==40
 for i,line in enumerate(rows):
  N,t,D,H,m,y,u=map(float,line.split())
  assert (N,t,D,H,m)==(n,100*(1+i//4),d,h,[1,2,64,128][i%4])
  assert math.isfinite(y) and y>=abs(u) and y>=obs.get((n,d,h,t-100,m),0)
  assert (n,d,h,t,m) not in obs
  obs[n,d,h,t,m]=y
 if n!=75 and h==1 and d==.025:
  prev=next(Path('../../round1267/scale/results').glob(f'*/{n}_1000_0.025_1.out')).read_text().splitlines()
  for t in range(100,1001,100):
   for m in (1,2,64,128):
    val=float(prev[96*(t//100-1)+2*int(math.log2(m))].split()[-1])
    controls.append(abs(obs[n,d,h,t,m]/val-1))
print(len(obs)//40,'of 72 batches',len(controls),'matching points, worst relative difference',max(controls,default=None))
def p(n,d,h,t,m):return math.log2(obs[n,d,h,t,m]/obs[n,d,h,t,2*m])
with open('summary.csv','w') as out:
 w=csv.writer(out);w.writerow('N dt h T peak_A peak_half peak_64 peak_128 pA p64'.split())
 for n,d,h,t,m in sorted(obs):
  if m==1:w.writerow([n,d,h,t,*[obs[n,d,h,t,j] for j in (1,2,64,128)],p(n,d,h,t,1),p(n,d,h,t,64)])
for n in sorted({k[0] for k in obs}):
 pts=[(d,h) for d in [.0125,.00625] for h in [.5,.25] if (n,d,h,1000,1) in obs]
 if len(pts)!=4:continue
 def delta(k):
  return max(abs(obs[n,*a,1000,k]/obs[n,*b,1000,k]-1) for a in pts for b in pts if (a[0]==b[0] or a[1]==b[1]) and a>b)
 dp=max(abs(p(n,*a,1000,64)-p(n,*b,1000,64)) for a in pts for b in pts if a[0]==b[0] or a[1]==b[1])
 print(n,'A peak %.4g, min growth %.3g, step/grid sensitivities (1,2,64,128)'%(obs[n,.00625,.25,1000,1],min(obs[n,d,h,1000,1]/obs[n,d,h,100,1] for d,h in pts)),*[round(delta(k),5) for k in (1,2,64,128)],'p64',round(p(n,.00625,.25,1000,64),5),'change',round(dp,5))
