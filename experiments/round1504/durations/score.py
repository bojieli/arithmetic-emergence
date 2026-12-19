from pathlib import Path
import json,csv
refs={(float(r['beta']),float(r['h']),float(r["dt"]),int(r["width"])):r for r in csv.DictReader(open('../../round1499/origins/summary.csv'))}
parent={(float(r['beta']),float(r['h']),float(r['dt']),float(r['width'])):r for r in csv.DictReader(open('../../round1503/merge/summary.csv'))}
seen=set();checks=[];rows=[]
for f in sorted(Path('results/1403').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 k=pct/100,h,d
 if k+(300,) not in parent:continue
 assert k not in seen
 seen.add(k)
 a,b=json.loads(f.read_text())
 for x,y in zip(a,b):
  w=int(x[0]);flags=[]
  for j,width in enumerate([w,2*w]):
   if width%20:continue
   ref=refs[k+(width,)]
   checks.append(abs(float(ref['median'])-x[1+j]))
   flags.append(ref['flag']=='True')
  if w in (300,600):
   prev=parent[k+(w,)]
   checks.extend(abs(float(prev[col])-x[j]) for col,j in [('oldA',7),('newA',8),('increased',3)])
   flags.append(prev['flag']=='True')
  delta=max(abs(x[3]-y[3]),max(abs(x[j]-y[j]) for j in (7,8))/max(x[7]+x[8],1e-14))
  rows.append(dict(beta=k[0],h=h,dt=d,**dict(zip('width before after increased rise numerator denominator oldA newA s t'.split(),x)),delta=delta,flag=any(flags) or delta>.01))
assert max(checks,default=0)<1e-9
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged rows',sum(r['flag'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted(seen):
  series=[r for r in rows if (r['beta'],r['h'],r['dt'])==k]
  assert len(series)==80
  for label,group in [('near',[r for r in series if 270<=r['width']<=330]),('broad',[r for r in series if r['width']%20==0])]:
   gains=[r['newA']-r['oldA'] for r in group]
   print(*k,label,len(group),sum(g>0 for g in gains),sum(r['increased']>.5 for r in group),*[round(v,7) for v in (min(gains),max(gains),min(r['increased'] for r in group))],group[gains.index(min(gains))]['width'],group[gains.index(max(gains))]['width'])
