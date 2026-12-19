from pathlib import Path
import json,csv
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for x in json.loads(f.read_text()):rows.append(dict(seed=int(seed),h=float(h),dt=float(d),**x))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*[r[k] for k in ('seed','site','valid','error','first','second','amp','direct','ppm')])
