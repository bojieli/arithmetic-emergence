import csv,json,numpy as np,statistics,gzip,base64
from pathlib import Path
source=Path('../../round1434/spatial')
gain=np.array(json.loads((source/'gains.json').read_text())['site'][:2])
training=[]
for run,ref in [(1392,1424),(1343,1432)]:
 f,=Path(f'results/{run}').glob('*/*.out')
 a=np.fromfile(f,dtype='<f8').reshape(28201,2,2)*gain
 file,=Path(f'../../round{ref}').glob('*/tables.json')
 n,raw=json.loads(file.read_text())['site']
 orig=np.frombuffer(gzip.decompress(base64.b64decode(raw)),dtype='<f8').reshape(-1,2)[:n:2]
 assert abs(orig-a[:,1]).max()<1e-9
 training.append(a)
rows=[];checks=[]
for f in sorted(Path('results/1434').glob('*/*.out')):
 old=json.loads((source/'results'/f.parent.name/f.name).read_text())['rows']
 data=np.fromfile(f,dtype='<f8').reshape(56401,3,2)*gain
 for idx in range(3):
  x=old[14+2*idx]
  e,h=x['eps'],x['h']
  assert e==[.003,.006,.01][idx] and x['noise']==1e-6
  for power in (0,1,2):
   c,b=[a[:,0]+(e/.006)**power*(a[:,1]-a[:,0]) if power else a[:,1] for a in training]
   knots=b+(h*h-.25)*(c-b)/.75
   mid=knots.mean(1)
   good=bool(np.diff(knots,axis=0).min()>0)
   gap=ind=pair=None
   if good:
    out=[]
    for j in range(2):
     q=knots[:,j];v=data[:,idx,j]
     i=np.clip(np.searchsorted(q,v)-1,0,len(q)-2)
     out.append(mid[i]+(v-q[i])*(mid[i+1]-mid[i])/(q[i+1]-q[i]))
    y=np.array(out).T
    assert np.diff(y,axis=0).min()>0
    r=(y[2400:]-y[:-2400])/1200-1
    ind=float(abs(r).max());pair=float(abs(r[:,0]-r[:,1]).max());gap=float(abs(y[:,0]-y[:,1]).max())
    if power==0 or e==.006:
     checks.extend(abs(x['predsite'+k]-u) for k,u in [('Gap',gap),('Individual',ind),('Pair',pair)])
   rows.append(dict(h=h,seed=x['seed'],eps=e,power=power,gap=gap,individual=ind,pair=pair,passed=good and gap<=.05 and max(ind,pair)<=.0005))
print(len(rows)//9,'of 24 batches',len(checks),'checks',max(checks,default=0))
assert max(checks,default=0)<1e-8
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['eps']) for r in rows}):
  g={(r['seed'],r['power']):r for r in rows if (r['h'],r['eps'])==k}
  seeds={s for s,p in g}
  def gap(s,p):return g[s,p]['gap'] if g[s,p]['gap'] is not None else float('inf')
  print(*k,len(seeds),sum(gap(s,2)<gap(s,0) for s in seeds),*[(p,sum(g[s,p]['passed'] for s in seeds),statistics.median(gap(s,p) for s in seeds)) for p in range(3)])
