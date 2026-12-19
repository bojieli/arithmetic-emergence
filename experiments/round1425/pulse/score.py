from pathlib import Path
import json,csv
rows=[];checks=[];done=0
for f in sorted(Path('results').glob('*/*/*.out')):
 run=int(f.parts[1])
 new=json.loads(f.read_text())
 if run!=1394:
  ref=Path('../../round1393/portable')/f
  old={(v['noise'],v['b'],v['window']):v for v in json.loads(ref.read_text())}
  assert len(new)==len(old)
  for x in new:
   v=old.pop((x['noise'],x['b'],x['window']))
   checks.append(abs(v['adjusted']-x['adjusted']))
 for x in new:x['run']=run
 rows.extend(new);done+=1
assert max(checks,default=0)<1e-7
print(done,'of 120 batches',len(checks),'rate checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 groups={}
 for x in rows:
  k=tuple(x[j] for j in ('run','width','h','dt','window','seed','noise'))
  groups.setdefault(k,[]).append(x)
 cases={}
 for k,v in groups.items():
  if k[-1]==0:continue
  paired=v+groups[k[:-1]+(0,)]
  assert len(paired)==4
  cases.setdefault(k[:5]+k[-1:],[]).append({j:max(r[j] for r in paired) for j in ('adjusted','mapped','gap','end','endpair')})
 for key,g in sorted(cases.items()):
  print(key,len(g),'gain, mapped, all',*[sum(x[j]<=.0005 for x in g) for j in ['adjusted','mapped']],sum(x['mapped']<=.0005 and max(x['end'],x['endpair'],x['gap'])<=.05 for x in g),'max ppm gap end',1e6*max(x['mapped'] for x in g),max(x['gap'] for x in g),max(x['end'] for x in g))
