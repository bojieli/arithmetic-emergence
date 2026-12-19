from pathlib import Path
import json,csv
files=sorted(Path('results/1343').glob('*/*.out'))
rows=[x for f in files for x in json.loads(f.read_text())]
print(len(files),'of 24 batches',len(rows),'records')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 groups={}
 for r in rows:groups.setdefault(tuple(r[k] for k in ('h','dt','eps','location')),[]).append(r)
 for k,g in sorted(groups.items()):
  if not k[2]:
   assert all(all(x[t]==g[0][t] for t in x if t!='seed') for x in g)
   g=g[:1]
  def span(field):
   vals=[x[field] for x in g if x[field]!=None]
   return (min(vals),max(vals)) if vals else None
  print(k,len(g),'ordinary,central,pair,held,gap',*[span(v) for v in ('ordinary','central','pair','held','gap')], 'pair first,feasible,held pass',sum(x['pair']!=None and x['pair']<min(x['ordinary'] or 1e8,x['central'] or 1e8) for x in g),sum(x['feasible'] for x in g),sum(x['held']<=.0005 for x in g))
