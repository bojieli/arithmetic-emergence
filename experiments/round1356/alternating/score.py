from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
checks=[];rows=[];seen=set();hashes=set()
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes.add(data['sha256'])
 assert len(data['rows'])==10
 ref=Path('../../round1351/oriented')/f
 if ref.exists():
  y,=[z for z in json.loads(ref.read_text())['rows'] if z['stop']==4800 and z['eps']==.006 and z['noise']==1e-6]
  x=data['rows'][0]
  checks.extend([abs(x['charge']-y['drift']),abs(max(x['ordinary'],x['central'],x['firstpair'])-y['selfpeak'])])
  for k in ['retention','scaled']:checks.append(abs(x[k]-y[k]))
 for i,x in enumerate(data['rows']):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,.006,[1e-6,1e-5][i%2],1.)
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['identified'] and x['timing'] and x['physical'])
  assert x['contrast']==[0,.05,.15,.30,.50][i//2]
  assert x['scale']==s and x['truthB']==.95
  x['retained']=x['retention']>=.5
  x['homologous']=x['scaled']>=.5
  x['both']=x['joint'] and x['homologous']
  rows.append(x)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('worst energy',max(x['energy'] for x in rows))
 groups=collections.defaultdict(list)
 for x in rows:groups[x['scale'],x['contrast'],x['noise'],x['h'],x['dt']].append(x)
 keys='identified accepted exact inferred readout timing retained homologous physical joint both'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),'worst error',max((x['local_error'] for x in g if x['local_error'] is not None),default=None),','.join(keys),*[sum(x[v] for x in g) for v in keys])

print('physical checks',len(checks),max(checks,default=None))
assert max(checks,default=0)<1e-7
