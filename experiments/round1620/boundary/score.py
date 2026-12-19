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
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,.01,[1e-6,1e-5][i%2],[.546875,.5546875,.5625,.5703125,.578125][i//2])
  assert all(math.isfinite(v) for v in x.values() if v is not None and not isinstance(v,dict))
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

from fractions import Fraction
certs=[]
for x in rows[::2]:
 valid=x['retention']>=.5 and x['core'] and x['charge']<.001 and x['energy']<=1e-5
 r=dict(seed=x['seed'],design=x['seed']==3801,h=x['h'],dt=x['dt'],lam=x['lam'],retention=x['retention'],loss=x['loss'],valid=valid)
 for k in ('site','sensor'):
  c=x[k+'Cert'];fail=False
  if c['readable']:
   (a,b),(u,v)=c['advances']
   fail=Fraction(a)*Fraction(v)*2000**2<Fraction(b)*Fraction(u)*1999**2
   assert fail==(c['failure'] is not None)
  r[k]=c.get('ppm');r[k+'Failure']=c.get('failure');r[k+'Qualifies']=valid and fail
 certs.append(r)
if certs:
 with open('certificates.csv','w') as f:
  w=csv.DictWriter(f,certs[0]);w.writeheader();w.writerows(certs)
 for k in sorted({(r['h'],r['dt'],r['lam']) for r in certs}):
  g=[r for r in certs if (r['h'],r['dt'],r['lam'])==k]
  print(k,len(g),'valid, site, sensor',*[sum(x[j] for x in g) for j in ('valid','siteQualifies','sensorQualifies')],'seeds',[x['seed'] for x in g if x['siteQualifies']])
