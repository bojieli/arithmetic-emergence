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
 trained={(r['site'],r['degree']):r['upper'] for r in json.loads(Path('fitclock.json').read_text())}
 for key in sorted(set((r['h'],r['dt'],r['seed'],r['site'],r['degree']) for r in rows)):
  g=[r for r in rows if (r['h'],r['dt'],r['seed'],r['site'],r['degree'])==key]
  assert len(g)==3
  values=[max(r[k] for r in g) for k in ('short','standard','maximum')]
  if key[:3]==(.5,.125,4401):assert abs(values[-1]-trained[key[3:]])<1e-4
  print(key,all(r['valid'] and r['forward'] for r in g),*[round(v,4) for v in values])
