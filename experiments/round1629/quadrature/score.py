from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 prev=Path('../../round1621/witness')/f
 ref={(r['site'],r['span']):r for r in json.loads(prev.read_text())} if prev.exists() else {}
 for r in json.loads(f.read_text()):
  if ref:assert abs(r['original']-ref[r['site'],r['span']]['fixed'])<1e-5
  rows.append(dict(seed=int(seed),h=float(h),dt=float(d),checked=bool(ref),**r))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(r['seed'],r['site'],r['span'],r['valid'],r['checked'],*[round(r[k],3) for k in ('jump','left','right','original','one','coarse','fine','grid')])
