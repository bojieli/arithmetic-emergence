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
 for r in rows:
  if r['kind']=='both':print(r['seed'],r['site'],r['run'],r['arm'],r['readable'],*[round(r[k],4) if r.get(k)!=None else '-' for k in ('reversal','predicted','relative','loss','oppositeTime','phaseAtLoss','maxPerp','meanPerp')])
