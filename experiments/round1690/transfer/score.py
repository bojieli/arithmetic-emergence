from pathlib import Path
import json,csv
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for r in json.loads(f.read_text()):
  success=r['valid'] and r['gain'][1][0]<.25 and r['after']<1
  rows.append(dict(seed=int(seed),h=float(h),dt=float(d),success=success,**r))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*[r[k] for k in ('seed','h','dt','site','success','wide','before','after')],r['gain'][1])
