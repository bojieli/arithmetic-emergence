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
paired=[];controls={};same=[]
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,width,probe,seed=expected[f.name]
 data=json.loads(f.read_text())
 for j,noise in enumerate([1e-6,1e-5]):
  key=(h,d,seed,noise)
  c=data['rows'][j]
  if key in controls:
   for k,v in c.items():
    if k=='width' or isinstance(v,dict):continue
    y=controls[key][k]
    if v is None or isinstance(v,bool):assert v==y
    else:same.append(abs(v-y))
  controls[key]=c
  g=[r for r in data['tests'] if r['noise'] in (0,noise)]
  assert len(g) in (2,4) and all((r['h'],r['dt'],r['width'],r['seed'])==(h,d,width,seed) for r in g)
  assert {r['b'] for r in g}=={.02,-.02}
  covered=len(g)==4
  paired.append(dict(width=width,h=h,dt=d,seed=seed,noise=noise,covered=covered,correct=covered and all(r['predicted']==r['actual'] for r in g),passed=covered and all(r['other'] and r['actual'] and r['rate']<=.0005 and r['gap']<=.05 for r in g),**{k:max(r[k] for r in g) for k in ('rate','gap','end','endpair','relative')}))
print('paired control checks',len(same),max(same,default=None))
assert max(same,default=0)<1e-7
if paired:
 with open('paired.csv','w') as f:
  w=csv.DictWriter(f,paired[0]);w.writeheader();w.writerows(paired)
 def key(x):return x['width'],x['h'],x['dt'],x['noise']
 for k in sorted(set(map(key,paired))):
  g=[x for x in paired if key(x)==k]
  print(k,len(g),'coverage correct passed',*(sum(x[j] for x in g) for j in ('covered','correct','passed')),'worst end',max(x['end'] for x in g))
