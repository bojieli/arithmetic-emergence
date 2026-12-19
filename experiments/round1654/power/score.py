from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for r in json.loads(f.read_text()):rows.append(dict(run=f.parts[1],seed=int(seed),h=float(h),dt=float(d),**r))
print(len(files),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for key in sorted({(r['run'],r['h'],r['dt'],r['eps']) for r in rows}):
  g=[r for r in rows if (r['run'],r['h'],r['dt'],r['eps'])==key]
  seeds={r['seed'] for r in g}
  assert len(g)==2*len(seeds)
  print(key,len(seeds),sum(all(r['valid'] and r['forward'] and r['fixed']<=500 for r in g if r['seed']==s) for s in seeds),*[round(max(r[k] for r in g if r['site']==site),3) for site in ('core','sensor') for k in ('raw','fixed')])
