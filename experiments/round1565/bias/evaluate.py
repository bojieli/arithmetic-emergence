from pathlib import Path
import csv,json,statistics
rows=[];checks=[];seen=set()
base=Path('../../round1563/instrument')
for f in sorted(Path('results/1434').glob('*/*.out')):
 prev=base/f
 if not prev.exists():continue
 for x,r in zip(json.loads(f.read_text()),json.loads(prev.read_text()),strict=True):
  assert all(x[k]==v for k,v in r.items())
  key=x['h'],x['seed'],x['eps']
  assert key not in seen
  seen.add(key)
  row=dict(h=key[0],seed=key[1],eps=key[2],accepted=x['accepted'],exact=x['exact'])
  if x['accepted']:
   o,v=x['ordinary'],x['iv']
   checks.extend([o['check'],v['check']])
   if v['worst'] is not None:checks.append(abs(v['worst']-r['new']['worst']))
   row.update(old=x['original'],forceShift=o['noisy']-x['original'],reduced=abs(o['remaining'])<=.25*abs(o['shift']),suppressed=abs(v['product'])<.1*abs(o['product']),**{tag+k:b for tag,d in [('ols',o),('iv',v)] for k,b in d.items()})
  rows.append(row)
assert max(checks,default=0)<1e-10
print(len(seen)//3,'of 24 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for h,e in sorted({(r['h'],r['eps']) for r in rows}):
  a=[r for r in rows if (r['h'],r['eps'])==(h,e)]
  g=[r for r in a if r['exact']]
  print(h,e,len(a),len(g),sum(r['reduced'] for r in g),sum(r['suppressed'] for r in g),*[statistics.median(r[k] for r in g) if g else None for k in ['olsshift','olsproduct','olsremaining','ivproduct','ivshift']])
