from pathlib import Path
from jobs import schedule
import csv,json
def key(r):return tuple(float(r[k]) for k in ('beta','h','dt'))
refs={key(r)+(int(r['width']),):r for r in csv.DictReader(open('../../round1505/transport/summary.csv'))}
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
seen=set();checks=[];rows=[];groups=[]
for f in sorted(Path('results').glob('*/*.out')):
 _,h,d,_,pct,_=expected[f.name]
 k=pct/100,h,d
 if k+(300,) not in refs:continue
 assert k not in seen
 seen.add(k)
 data=json.loads(f.read_text())
 assert data['reference']==json.loads((Path('../../round1403/flux')/f).read_text())['sha256']
 assert data['overlap']<1e-8 and [x['radius'] for x in data['rows']]==[12,24,48,96]
 for entry in data['rows']:
  radius=entry['radius']
  failed=any(c['flag'] for c in entry['checks'])
  subset=[]
  assert len(set(p[0] for p in entry['pairs']))==len(entry['pairs'])==80
  for w,a,b in entry['pairs']:
   ref=refs[k+(w,)]
   if radius==24:
    checks.extend(abs(x-float(ref[col])) for x,col in zip([a[0],b[0],a[1],b[1]],['old','new','charge','double']))
   delta=max(abs(t[1]-v) for t in (a,b) for v in t[2:5])/max(a[1]+b[1],1e-14)
   delta=max(delta,max(abs(t[0]-t[5]) for t in (a,b))/max(a[0]+b[0],1e-14))
   flag=failed or delta>.01 or ref['flag']=='True'
   row=dict(beta=k[0],h=h,dt=d,radius=radius,width=w,old=a[0],new=b[0],charge=a[1],double=b[1],opposite=a[0]<b[0] and a[1]>b[1],ratio=a[1]/float(ref['charge']),delta=delta,flag=flag)
   rows.append(row)
   if w%20==0:subset.append(row)
   if w==300:primary=row
  assert len(subset)==56
  groups.append([*k,radius,primary['opposite'],round(primary['ratio'],6),primary['flag'],sum(r['opposite'] and not r['flag'] for r in subset),sum(r['flag'] for r in subset)])
assert max(checks,default=0)<1e-8
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged rows',sum(r['flag'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for g in sorted(groups):print(*g)
