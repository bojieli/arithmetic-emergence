from pathlib import Path
import json,csv
rows=[];checks=[];done=0
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round1350/paired')/f
 if not ref.exists():continue
 old={(v['noise'],v['b'],v['window']):v for v in json.loads(ref.read_text())}
 new=json.loads(f.read_text())
 assert len(new)==len(old)
 for x in new:
  v=old.pop((x['noise'],x['b'],x['window']))
  checks.append(abs(v['forced']-x['original']))
 rows.extend(new);done+=1
assert max(checks,default=0)<1e-7
print(done,'of 72 batches',len(checks),'rate checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 groups={}
 for x in rows:
  k=tuple(x[j] for j in ('width','h','dt','window','seed','noise'))
  groups.setdefault(k,[]).append(x)
 cases={}
 for k,v in groups.items():
  if k[-1]==0:continue
  paired=v+groups[k[:-1]+(0,)]
  assert len(paired)==4
  cases.setdefault(k[:4]+k[-1:],[]).append({j:max(r[j] for r in paired) for j in ('original','estimated','adjusted','impact','final','finalpair')})
 for key,group in sorted(cases.items()):
  print(key,len(group),'original, estimated, adjusted, plus offsets',*[sum(g[j]<=.0005 for g in group) for j in ('original','estimated','adjusted')],sum(g['adjusted']<=.0005 and max(g['final'],g['finalpair'])<=.05 for g in group),'max ppm',*[round(1e6*max(g[j] for g in group),3) for j in ('adjusted','impact')])
