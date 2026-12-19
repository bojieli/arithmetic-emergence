from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for r in json.loads(f.read_text()):rows.append(dict(run=f.parts[1],seed=int(seed),h=float(h),dt=float(d),**r))
print(len(files),'of 72 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for key in sorted({(r['run'],r['h'],r['dt'],r['seed'],r['site']) for r in rows}):
  g=[r for r in rows if (r['run'],r['h'],r['dt'],r['seed'],r['site'])==key]
  if key[0]=='1655':
   b=next(r for r in g if r['arm']==4)
   print(key,'component test',b['group'],*[round(b[k],5) for k in ('velocity','missP','missM','cross')])
  test=[r for r in g if r['arm'] in ((1,3,4) if key[0]=='1655' else (3,))]
  print(key,all(r['valid'] for r in test),*[round(max(r[k] for r in test),3) for k in ('raw','P','U','E')])
