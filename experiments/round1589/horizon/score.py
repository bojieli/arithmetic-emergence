from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
rows=[];seen=set();hashes=set()
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes.add(data['sha256'])
 assert len(data['rows'])==10
 for i,x in enumerate(data['rows']):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,.01,[1e-6,1e-5][i%2],[.3125,.4375,.53125,.59375,.65625][i//2])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['identified'] and x['timing'] and x['physical'])
  x['bias']=None if x['estimate'] is None else x['estimate']-x['lam']
  rows.append(x)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('worst energy',max(x['energy'] for x in rows))
 groups=collections.defaultdict(list)
 for x in rows:groups[x['lam'],x['noise'],x['h'],x['dt']].append(x)
 keys='identified accepted exact inferred readout timing physical joint'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),'worst error',max((abs(x['bias']) for x in g if x['bias'] is not None),default=None),','.join(keys),*[sum(x[v] for x in g) for v in keys])
limits=[];verified=0
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 data=json.loads(f.read_text())
 old=json.loads((Path('../../round1560/heldout/results')/f.parent.name/f.name).read_text())
 assert old['sha256']==data['reference']
 assert len(data['limits'])==5
 ref=Path('../../round1587/minimax/results/1560')/f.parent.name/f.name
 oracle=json.loads(ref.read_text()) if ref.exists() else None
 for i,r in enumerate(data['limits']):
  lam=data['rows'][2*i]['lam']
  r.update(h=h,dt=d,seed=seed,lam=lam,matched=None,discrepancy=None)
  if oracle is not None:
   prev=oracle[6*i+2]
   assert prev['target']==lam and prev['interval']=='all' and prev['loc']=='pooled'
   r['discrepancy']=abs(prev['upper']-r['upper9600'])
   r['matched']=r['discrepancy']<1e-8 and r['delta']<1e-8
  for t in ['9600','14400','19200']:
   assert abs(r['upper'+t]-r['lower'+t])<1e-8
  limits.append(r)
 if oracle is not None:verified+=1
print(verified,'of 24 prefix comparisons')
if limits:
 with open('limits.csv','w') as f:
  w=csv.DictWriter(f,limits[0]);w.writeheader();w.writerows(limits)
 for k in sorted({(r['h'],r['dt'],r['lam']) for r in limits}):
  g=[r for r in limits if (r['h'],r['dt'],r['lam'])==k]
  print(k,len(g),'prefix mismatches',[r['seed'] for r in g if r['matched'] is False],'feasible',*[sum(r['upper'+t]<=.0005 for r in g) for t in ['9600','14400','19200']],'infeasible',sum(r['lower19200']>.0005 for r in g),'late losses',[r['seed'] for r in g if r['last']>.0005>=r['first']])
