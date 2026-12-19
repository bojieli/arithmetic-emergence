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
 for r in rows:print(r['seed'],r['site'],r['count'],r['valid'],round(r['baseline'],3),round(r['minimum'],7),r['capped'],r['lower'],r['upper'])
