from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==48
checks=[];rows=[];seen=set();hashes=set()
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes.add(data['sha256'])
 assert len(data['rows'])==20
 ref=Path('../../round1340/compact')/f
 if ref.exists():
  for x,y in zip(data['rows'][:10],json.loads(ref.read_text())['rows'],strict=True):
   for k,v in y.items():
    if k=='energy':continue
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(x[k]-v))
 for i,x in enumerate(data['rows']):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,[0,.001,.003,.006,.01][i%10//2],[1e-6,1e-5][i%2],1.)
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['identified'] and x['timing'] and x['physical'])
  x['bias']=None if x['estimate'] is None else x['estimate']-x['lam']
  assert x["stop"]==[4800,round(4800*s*s)][i//10]
  assert x['scale']==s and x['truthB']==.95/s**2
  x['retained']=x['retention']>=.5
  x['homologous']=x['scaled']>=.5
  x['both']=x['joint'] and x['homologous']
  rows.append(x)
print(len(seen),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('worst energy',max(x['energy'] for x in rows))
 groups=collections.defaultdict(list)
 for x in rows:groups[x['stop'],x['scale'],x['eps'],x['noise'],x['h'],x['dt']].append(x)
 keys='identified accepted exact inferred readout timing retained homologous physical joint both'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),'worst error',max((abs(x['bias']) for x in g if x['bias'] is not None),default=None),','.join(keys),*[sum(x[v] for x in g) for v in keys])

print('prefix checks',len(checks),max(checks,default=None))
assert max(checks,default=0)<1e-7
