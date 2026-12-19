from pathlib import Path
from math import fsum,isfinite
import json
c=1.0995090485081085
ref=json.loads(Path('reference.json').read_text())
def score(path):
 raw=[list(map(float,line.split())) for line in path.read_text().splitlines()]
 dt=raw[0][0]
 assert all(len(row)==31 and all(isfinite(x) for x in row) and abs(row[0]-dt*(n+1))<1.e-8 for n,row in enumerate(raw))
 out={}
 for key in ('gate','extended'):
  rows=[v for v in raw if v[0]<=40/c+10 and (key=='extended' or v[0]>=40/c-10)]
  for mode in (0,1):
   z=[v[1+15*mode:1+15*mode+13] for v in rows]
   width=dt*fsum(v[1] for v in z)
   labels='exit normal entry stored_start stored_end direct feedback saturation quartic boundary energy curvature residual'.split()
   data={k:dt*fsum(v[i] for v in z)/width for i,k in enumerate(labels)}
   data['stored_start']=z[0][3]/width
   data['stored_end']=z[-1][4]/width
   data['retained']=data['stored_end']-data['stored_start']
   data['closure']=sum(data[k] for k in ('entry','direct','feedback','saturation'))-data['retained']-data['exit']
   data['identity']=sum(data[k] for k in ('boundary','energy','curvature','quartic','residual'))-data['direct']
   out[f'{key}/{mode}']=data
   if mode:print(path.name,key,*[f'{k}={v*1.e6:.7g}' for k,v in data.items() if k!='normal'])
  suffix=path.name.replace('flux','wave')
  if key=='gate':
   ori=out['gate/1']['exit']-out['gate/0']['exit']
   matched=ref[suffix]['10']['response']['theta']
   print('reference',ori-matched)
   assert abs(ori-matched)<1.e-13
 return out
out={p.name:score(p) for p in sorted(Path('.').glob('flux.*.dat'))}
Path('results.json').write_text(json.dumps(out,indent=1))
