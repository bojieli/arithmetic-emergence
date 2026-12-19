from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for r in json.loads(f.read_text()):rows.append(dict(run=f.parts[1],seed=int(seed),h=float(h),dt=float(d),**r))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for r in rows:
  if r['arm']==4:
   g=[t for t in rows if all(t[k]==r[k] for k in ('h','dt','seed','site'))]
   print(r['h'],r['dt'],r['amp'],r['site'],r['group'],*[round(r[k],7) for k in ('low','high','relative','oddLow','oddHigh','projection')],*[max(t[k] for t in g) for k in ('raw','E','oracle')])
