import csv,json,collections,math
from pathlib import Path
files=list(Path('results').glob('*/*/*.out'))
rows=[];groups=collections.defaultdict(list);seen=set();checks=0
for f in sorted(files):
 run=f.parent.parent.name
 a=json.loads(f.read_text())
 assert len(a)==32 and (run,f.name) not in seen
 seen.add((run,f.name))
 if run=='1316':
  p=Path('../../round1318/readout/results/1316')/f.parent.name/f.name
  ref=json.loads(p.read_text()) if p.exists() else []
 else:
  ref=json.loads((Path('../../round1351/oriented/results')/f.parent.name/f.name).read_text())['rows']
 for x in a:
  assert all(math.isfinite(y) for y in x.values() if y is not None)
  x['run']=run
  x['fresh']=x['seed']!=84
  if x['t']==1200 and ref:
   m=[r for r in ref if (r['eps'],r['noise'])==(x['eps'],x['noise'])]
   if x['known']:
    assert all((r['exact'],r['accepted'])==(x['exact'],x['accepted']) and r['inferred']==x['hit'] for r in m)
    checks+=1
   if run=='1351':
    for r in m:x['joint'+str(r['stop'])]=x['hit'] and r['combined']
  for t in [4800,7500]:x.setdefault('joint'+str(t),None)
  rows.append(x)
  groups[tuple(x[k] for k in ['run','case','fresh','h','dt','eps','noise','known','t'])].append(x)
print(len(files),'of 35 batches, known checks',checks)
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  print(*k,len(g),'accepted, wrong graph, hit, combined 4800 and 7500',sum(x['accepted'] for x in g),sum(x['accepted'] and not x['exact'] for x in g),sum(x['hit'] for x in g),*[sum(x['joint'+str(t)] is True for x in g) for t in [4800,7500]])
