from pathlib import Path
import json,csv
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for r in json.loads(f.read_text()):rows.append(dict(seed=int(seed),h=float(h),dt=float(d),**r))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt'],r['eps']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['eps'])==key]
  seeds={r['seed'] for r in g}
  assert len(g)==6*len(seeds)
  if not key[2]:assert len({r['maximum'] for r in g})<=6
  print(key,len(seeds),sum(all(r['valid'] and r['forward'] and r['maximum']<=500 for r in g if r['seed']==s) for s in seeds),*[round(max(r[k] for r in g if r['site']==site),7) for site in ('core','sensor') for k in ('maximum','change')])
