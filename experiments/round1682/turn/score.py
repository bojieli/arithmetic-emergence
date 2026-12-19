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
  if r['center']==28 and (r['run']!='1649' or r['arm']==1):print(r['run'],r['seed'],r['arm'],r['site'],r['physical'],r['scalar'],r['excluded'],r['refuted'],*[round(r[k],5) if r[k]!=None else '-' for k in ('initial','drift','minX','maxX','pred','cross','obs')])
 for key in sorted({(r['h'],r['dt'],r['seed']) for r in rows}):
  g=[r for r in rows if r['center']==28 and (r['h'],r['dt'],r['seed'])==key]
  assert len(g)==10
  print('orientation',key,all(r['physical'] and ((r['obs'] is None)==(r['arm']<2)) for r in g if r['arm']!=2),[r['obs'] for r in g if r['arm']==2])
