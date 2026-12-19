from pathlib import Path
import csv,json
refs={(float(r['beta']),float(r['h']),float(r['dt']),int(r['width'])):r for r in csv.DictReader(open('../../round1498/compensation/summary.csv'))}
seen=set();checks=[];rows=[]
for f in sorted(Path('results/1403').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 k=pct/100,h,d
 if k+(100,) not in refs:continue
 assert k not in seen
 seen.add(k)
 a=json.loads(f.read_text())
 assert [r['width'] for r in a]==list(range(100,2401,20))
 parent=any(refs[k+(n,)][j]=='True' for n in [100,300,600,1200] for j in ['flag','parent'])
 for r in a:
  if k+(r['width'],) in refs:
   b=refs[k+(r['width'],)]
   checks.extend(abs(r[x]-float(b[y])) for x,y in [('S','S'),('T','T'),('first','simultaneous')] if r[x]!=None)
  rows.append(dict(beta=k[0],h=h,dt=d,flag=parent or r.get('diff',1)>.01 or r['undefined']>0,**r))
assert max(checks,default=0)<1e-8
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged',sum(r['flag'] for r in rows),'undefined',sum(r['undefined'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for k in sorted(seen):
  if k[0]!=.5:continue
  g=[r for r in rows if (r['beta'],r['h'],r['dt'])==k and not r['flag']]
  for n in [300,600,1200]:
   z=[r for r in g if abs(r['width']-n)<=n/10]
   for r in z:
    if r['width']==n:print(*k,n,*[round(r[j],5) for j in ['low','median','high','majority']],len(z),min(x['median'] for x in z),max(x['median'] for x in z))
  if g:
   x=max(g,key=lambda r:r['high']-r['low'])
   print(*k,'most sensitive',x['width'],x['high']-x['low'])
