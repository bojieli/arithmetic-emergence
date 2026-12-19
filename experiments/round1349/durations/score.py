from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==48
fit_checks=[];checks=[];rows=[];seen=set();hashes=set()
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes.add(data['sha256'])
 assert len(data['rows'])==10
 ref=Path('../../round1340/compact')/f.with_name(f.name.replace('_'+str(profile)+'_1_', '_1_1_'))
 if ref.exists():
  for x,y in zip(data['rows'][:2],json.loads(ref.read_text())['rows'][6:8],strict=True):
   for k,v in y.items():
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(x[k]-v))
 for i,x in enumerate(data['rows']):
  assert x['width']==profile
  for w in ['32','120','1200']:
   y=x['first'][w]
   z=x['detector'][w] if x['detector'] else [None,None]
   x['first'+w]=max(y)
   x['obs'+w]=max(z) if z[0] is not None else None
   x['pass'+w]=bool(x['readout'] and x['identified'] and x['core'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and max(y+z)<=.0005)
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,.006,[1e-6,1e-5][i%2],1.)
  assert all(math.isfinite(v) for v in x.values() if v is not None and not isinstance(v,dict))
  assert x['joint']==(x['identified'] and x['timing'] and x['physical'])
  assert x['pulse']==[0,.002,-.002,.02,-.02][i//2]
  refrow=data['rows'][i%2]
  for key in ['accepted','exact']:assert x[key]==refrow[key]
  for key in ['estimate','B']:
   if x[key] is None or refrow[key] is None:assert x[key]==refrow[key]
   else:fit_checks.append(abs(x[key]-refrow[key]))
  for k in [0,1]:
   x[f'shift{k}']=x[f'age{k}']-refrow[f'age{k}'] if x['readout'] and refrow['readout'] else None
  x['shiftpair']=x['shift0']-x['shift1'] if x['shift0'] is not None else None
  x['offsetok']=x['shiftpair'] is not None and max(abs(x[k]) for k in ('shiftpair','shift0','shift1'))<=.05
  x['latepass']=x['readout'] and max(x['latepair'],x['lateindividual'])<=.0005
  x['bias']=None if x['estimate'] is None else x['estimate']-x['lam']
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
 for x in rows:groups[x['width'],x['pulse'],x['noise'],x['h'],x['dt']].append(x)
 keys='identified accepted exact inferred readout timing retained homologous physical joint both latepass pass32 pass120 pass1200 offsetok'.split()
 for k,g in sorted(groups.items()):
  print(*k,len(g),'worst error',max((abs(x['bias']) for x in g if x['bias'] is not None),default=None),','.join(keys),*[sum(x[v] for x in g) for v in keys])

print('control checks',len(checks),max(checks,default=None))
assert max(checks,default=0)<1e-7

print('training fit differences',len(fit_checks),max(fit_checks,default=None))
assert max(fit_checks,default=0)<1e-10
