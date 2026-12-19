from pathlib import Path
import json,csv
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 ref=Path('../../round1672/moments/results/1651')/f.parent.name/f.name
 for x in json.loads(f.read_text()):
  old=next(t['error'] for t in json.loads(ref.read_text()) if t['site']==x['site']) if ref.exists() else None
  rows.append(dict(seed=int(seed),h=float(h),dt=float(d),previous=old,improvement=old/x['error'] if old else None,**x))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*[r[k] for k in ('seed','site','valid','error','first','second','projection','improvement')])
