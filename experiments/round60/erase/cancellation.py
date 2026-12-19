import json,cmath,math
from pathlib import Path
data=json.loads(Path('results.json').read_text())
out=[]
for g in data:
 rows=[]
 for r in g['rows']:
  def d(v):return 3*round(5*cmath.phase(v*v)/(2*math.pi))%5 if abs(v)>1e-12 else None
  x,y,z=[complex(r[k]['re'],r[k]['im']) for k in ['inner','outer','base']]
  rows.append(dict(a=r['a'],b=r['b'],fraction=abs(x+y)/(abs(x)+abs(y)),linear_sum=d(x+y)==r['a']*r['b']%5,untouched=r['base']['ok'],diff=abs(x+y-z),remainder_ratio=abs(x+y-z)/abs(z)))
 out.append(dict(t=g['t'],rows=rows))
x=[r for r in out[3]['rows'] if not r['untouched']]
print(len(x),sum(r['linear_sum'] for r in x),min(r['fraction'] for r in x),max(r['fraction'] for r in x),min(r['remainder_ratio'] for r in x),max(r['remainder_ratio'] for r in x))
Path('cancellation.json').write_text(json.dumps(out,indent=1))
