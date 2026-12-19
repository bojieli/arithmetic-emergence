from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
fit_checks=[];checks=[];rows=[];seen=set();hashes=set()
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes.add(data['sha256'])
 assert len(data['rows'])==10
 refs=list(Path('../../round1364/partition/results').glob('*/'+f'{s}_{h}_{d}_3_{probe}_{seed}.out'))
 if refs:
  controls=[r for r in json.loads(refs[0].read_text())['rows'] if r['stop']==4800 and r['eps']==(.006 if probe else 0)]
  for x,y in zip(data['rows'][:2],controls,strict=True):
   for k in ['accepted','inferred','exact','readout']:assert x[k]==y[k]
   for k in ['error','individual','pair','retention','scaled']:
    if y[k] is None:assert x[k] is None
    else:checks.append(abs(x[k]-y[k]))
   checks.extend([abs(x['charge']-y['drift']),abs(max(x['ordinary'],x['central'],x['firstpair'])-y['selfpeak'])])
 for i,x in enumerate(data['rows']):
  assert x['width']==384
  for w in ['32','120','1200']:
   y=x['first'][w]
   z=x['detector'][w] if x['detector'] else [None,None]
   x['first'+w]=max(y)
   x['obs'+w]=max(z) if z[0] is not None else None
   x['pass'+w]=bool(x['readout'] and x['core'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and max(y+z)<=.0005)
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'])==(h,d,seed,.006 if probe else 0,[1e-6,1e-5][i%2])
  assert all(math.isfinite(v) for v in x.values() if v is not None and not isinstance(v,dict))
  assert x['joint']==(x['timing'] and x['physical'])
  assert x['pulse']==[0,.002,-.002,.02,-.02][i//2]
  refrow=data['rows'][i%2]
  for key in ['accepted','exact']:assert x[key]==refrow[key]
  for k in [0,1]:
   x[f'shift{k}']=x[f'age{k}']-refrow[f'age{k}'] if x['readout'] and refrow['readout'] else None
  x['shiftpair']=x['shift0']-x['shift1'] if x['shift0'] is not None else None
  x['offsetok']=x['shiftpair'] is not None and max(abs(x[k]) for k in ('shiftpair','shift0','shift1'))<=.05
  x['latepass']=x['readout'] and max(x['latepair'],x['lateindividual'])<=.0005
  x['primary']=x['offsetok'] and x['pass1200']
  assert x['scale']==s and x['truthB']==.95
  x['beta']=probe/100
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
 for x in rows:groups[x['beta'],x['pulse'],x['noise'],x['h'],x['dt']].append(x)
 keys='primary accepted exact inferred readout timing retained homologous physical joint both latepass pass32 pass120 pass1200 offsetok'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),','.join(keys),*[sum(x[v] for x in g) for v in keys])

print('control checks',len(checks),max(checks,default=None))
assert max(checks,default=0)<1e-7

from forecast import forecast
forecast(rows,'forecast.csv')
