"""Compare R63 and R62 repeated scenarios and verify unchanged control records."""
from run import *
base=Path('../../round62/reset')
a=json.loads((base/'results.json').read_text());b=json.loads(Path('results.json').read_text())
def by(r):return r['blank'],r['a'],r['mode'],r['t']
x={by(r):r for r in a['records']};y={by(r):r for r in b['records']}
assert set(x)==set(y) and len(x)==600
max_delta=0;counts=0
for (h,q),(j,p) in zip(read(base/'0.bin'),read('0.bin')):
 assert h[:8]==j[:8]
 if h[2] in (0,5,6,11,12) or h[3]==212:
  counts+=1
  max_delta=max(max_delta,max(abs(e-f) for e,f in zip(h[:18],j[:18])),max(abs(e-f) for e,f in zip(q,p)))
assert counts==280 and max_delta<1e-7
diag=list(map(float,Path('main.log').read_text().strip().splitlines()[-1].split()[-2:]))
assert len(diag)==2 and max(diag)<1e-10
out=[]
for blank in (0,1):
 for m in range(15):
  keys=[k for k in x if k[0]==blank and k[2]==m and k[3]>212]
  assert len(keys)==16
  out.append(dict(blank=blank,mode=m,mask=y[keys[0]]['mask'],different_predictions=sum(x[k]['pred']!=y[k]['pred'] for k in keys),r62=sum(x[k]['correct'] for k in keys),r63=sum(y[k]['correct'] for k in keys),max_share_change=max(abs(x[k]['share']-y[k]['share']) for k in keys)))
print('unchanged',counts,max_delta,'audit',diag)
print('different carrier',sum(r['different_predictions'] for r in out if not r['blank']))
print('different blank',sum(r['different_predictions'] for r in out if r['blank']))
Path('comparison.json').write_text(json.dumps(dict(records=counts,maximum=max_delta,audit=diag,groups=out),indent=1)+'\n')
