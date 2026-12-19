import json,csv,math
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'))
rows=[]
for f in files:
 a=json.loads(f.read_text())
 ref=Path('../../round1626/free')/f
 if ref.exists():
  b=json.loads(ref.read_text())
  assert all(abs(x['free']-y['free'])<1e-10 for x,y in zip(a,b,strict=True))
 for R in [12,24]:
  z={r['time']:r for r in a if r['radius']==R}
  r=z[9600]
  rows.append(dict(seed=r['seed'],h=r['h'],dt=r['dt'],radius=R,checked=ref.exists(),change=max(x['change'] for x in z.values()),drift=max(x['drift'] for x in z.values()),exponent=math.log2(z[4800]['step']/r['step']),step=r['step']))
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*r.values())
