import json
from pathlib import Path
from jobs import schedule
expected={'_'.join(map(str,j))+'.out' for rank in range(24) for j in schedule(rank)}
seen=set()
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name in expected and f.name not in seen
 seen.add(f.name)
 d=json.loads(f.read_text());rows=d['rows']
 assert len(rows)==12
 for stride in [4,1]:
  for site in range(3):
   g=[x for x in rows if x['stride']==stride and x['site']==site]
   assert len(g)==2
   print(f.stem,stride,site,all(r['valid'] for r in g),all(r['passed'] for r in g),*[round(max(r[k] for r in g),6) for k in ('rates','pairs','peak','spread')],d['ret'],d.get('replay'))
print(len(seen),'of 25 batches')
