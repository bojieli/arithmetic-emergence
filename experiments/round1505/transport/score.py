from pathlib import Path
import csv,json
def key(r):return tuple(float(r[k]) for k in ('beta','h','dt'))
parent={key(r)+(float(r['width']),):r for r in csv.DictReader(open('../../round1504/durations/summary.csv'))}
refs={key(r):r for r in csv.DictReader(open('../../round1430/mean/summary.csv')) if r['label']=='excess'}
seen=set();checks=[];rows=[]
for f in sorted(Path('results/1403').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 k=pct/100,h,d
 if k+(300,) not in parent:continue
 assert k not in seen
 seen.add(k)
 totals,pairs=json.loads(f.read_text())
 ref=refs[k]
 assert len(pairs)==80
 for j,labels in [(1,['core','net']),(2,['inside','outside','flux'])]:
  x,y=totals[j]
  expected=float(ref['core']) if j==1 else float(ref['inside'])+float(ref['flux'])
  checks.extend([abs(x-expected),abs(x+y-(float(ref['net']) if j==1 else float(ref['inside'])+float(ref['outside'])))])
 for w,a,b in pairs:
  r=parent[k+(w,)]
  checks.extend([abs(a[0]-float(r['oldA'])),abs(b[0]-float(r['newA']))])
  delta=max(abs(t[1]-v) for t in (a,b) for v in t[2:])/max(a[1]+b[1],1e-14)
  rows.append(dict(beta=k[0],h=h,dt=d,width=w,old=a[0],new=b[0],charge=a[1],double=b[1],change=b[1]-a[1],delta=delta,flag=delta>.01 or r['flag']=='True'))
assert max(checks,default=0)<1e-9
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged rows',sum(r['flag'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted(seen):
  group={r['width']:r for r in rows if key(r)==k}
  subset=[r for w,r in group.items() if w%20==0]
  print(*k,sum(r['change']<0 for r in subset),len(subset),*[round(group[w][col],7) for w in (300,304) for col in ('old','charge','double','change')],max(r['delta'] for r in group.values()))
