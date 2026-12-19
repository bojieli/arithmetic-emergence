from pathlib import Path
from jobs import schedule
import math,csv
expected={'_'.join(map(str,job))+'.out':job for _,job in schedule()}
seen=set()
rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 n,T,d,h,k=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==4*(1+T//5)
 for i,(N,t,D,H,K,j,peak,net,amp,r,extra,upper,top,total) in enumerate(z):
  assert (N,t,D,H,K,j)==(n,5*(i//4),d,h,k,i%4)
  assert all(map(math.isfinite,z[i])) and 0<=top<=upper<=extra<=1 and total>0
  assert abs(net)<=peak and (i<4 or peak>=z[i-4][6])
 for j in range(2):
  a,b=z[j::4],z[j+2::4]
  assert a[0][6:]==b[0][6:] and a[0][6]==0
  row=dict(n=n,k=k,divisor=2**j,dt=d,h=h)
  for label,x in [('in',a),('out',b)]:
   assert x[-1][6]>0
   for key,val in dict(peak=x[-1][6],amp=max(v[8] for v in x)/x[0][8],radius=min(v[9] for v in x),early=x[1][9]-x[0][9],upper=max(v[11] for v in x)).items():
    row[label+'_'+key]=val
  row['logratio']=math.log10(row['in_peak'])-math.log10(row['out_peak'])
  rows.append(row)
print(len(seen),'of',len(expected),'batches, matched launch diagnostics',len(rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for div in (1,2):
 s=[r for r in rows if r['divisor']==div]
 print('divisor',div,len(s),'early signs',sum(r['in_early']<0<r['out_early'] for r in s))
 for key in ('peak','amp','radius','upper'):
  groups={}
  for r in s:
   diff=(r['in_'+key]-r['out_'+key])*(-1 if key=='radius' else 1)
   groups.setdefault((r['n'],r['k']),[]).append((diff>0)-(diff<0))
  print(key,'wins',sum(x>0 for g in groups.values() for x in g),'ties',sum(x==0 for g in groups.values() for x in g),'rank changes',[p for p,g in groups.items() if len(set(g))>1])
 for r in s:
  if r['h']==.5 and r['dt']==.0125:
   print(r['n'],r['k'],'%.3g %.3g %.2f %.3f %.3f'%(r['in_peak'],r['out_peak'],r['logratio'],r['in_amp'],r['out_amp']))
