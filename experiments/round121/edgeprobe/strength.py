from cases import *
from pathlib import Path
import json
def total(rule,key):
 lines=Path(f'{rule}-{key}.log').read_text().splitlines()
 v=[float(l.split()[2]) for l in lines if l.startswith('strength ')]
 g=cases[key][3]
 assert len(v)==cases[key][1] and min(v)>0
 return g*.008*sum(e[i%4]*s for i,s in enumerate(v))/sum(e[i%4]**2 for i in range(len(v)))
def primary(f):
 return next(row for row in json.loads(Path(f).read_text()) if row['d']==40 and row['mode']==1)
ref=primary('../../round119/delayed/main.json')
p0=ref['paired']['mean']['phase']
J0=total('cubic','main')
rows={}
for rule in ['cubic','edge','affine']:
 if not Path(rule+'-main.json').is_file():continue
 r=primary(rule+'-main.json')
 J=total(rule,'main')
 p=r['paired']['mean']['phase']
 rows[rule]=dict(J=J,J_ratio=J/J0,field_ratio=r['mean_field']/ref['mean_field'],
      phase=p,phase_ratio=p/p0,corrected=p/p0*J0/J)
 if rule=='cubic':assert abs(p/p0-1)<.001
 print(rule,rows[rule])
Path('strength.json').write_text(json.dumps(rows,indent=1))
