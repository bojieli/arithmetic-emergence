from pathlib import Path
import json,math,csv,collections
rows=[];groups=collections.defaultdict(list);seen=set();checks=[];cross=[];by={}
for f in sorted(Path('results').glob('*/*/*.out')):
 run=f.parent.parent.name
 assert (run,f.name) not in seen
 seen.add((run,f.name))
 folder={'1329':'persistence','1335':'double'}[run]
 b=json.loads((Path(f'../../round{run}/{folder}/results')/f.parent.name/f.name).read_text())['rows'][10:]
 a=json.loads(f.read_text())
 assert len(a)==len(b)==10
 for x,y in zip(a,b,strict=True):
  assert all(x[k]==y[k] for k in ('seed','stop','lam','noise','h','dt','physical','core'))
  assert all(v is None or math.isfinite(v) for v in x.values())
  checks.extend(abs(x[k]-y[k]) for k in ('retention','energy','charge','firstpair','ordinary','central'))
  if x['exact'] and y['exact']:
   assert x['bands']==y['bands']
   checks.extend(abs(x[k]-y[k]) for k in ('error','pair','individual'))
  x['known']=y['joint']
  x['missed']=y['joint'] and not x['joint']
  x['bias']=x['estimate']-x['lam'] if x['estimate'] is not None else None
  key=tuple(x[k] for k in ('seed','h','dt','lam','noise'))
  if key in by:
   for k in ('B','estimate'):
    assert (x[k] is None)==(by[key][k] is None)
    if x[k] is not None:cross.append(abs(x[k]-by[key][k]))
  by[key]=x
  rows.append(x)
  groups[tuple(x[k] for k in ('stop','lam','noise','h','dt'))].append(x)
print(len(seen),'of 96 batches, shared checks',len(checks),max(checks,default=None),'cross-duration checks',len(cross),max(cross,default=None))
assert max(checks+cross,default=0)<1e-7
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 keys='identified accepted exact inferred readout timing physical known joint missed'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),'worst error',max((abs(x['bias']) for x in g if x['bias'] is not None),default=None),','.join(keys),*[sum(x[v] for x in g) for v in keys])
