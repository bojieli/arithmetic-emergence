from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for r in json.loads(f.read_text()):rows.append(dict(seed=int(seed),h=float(h),dt=float(d),**r))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted(set((r['h'],r['dt'],r['lam'],r['duration'],r['site']) for r in rows)):
  g=[r for r in rows if (r['h'],r['dt'],r['lam'],r['duration'],r['site'])==key]
  print(key,len(g),sum(r['valid'] for r in g),sum(r['passed'] for r in g),*[round(max(r[k] for r in g),3) for k in ('first','second','diff')])
