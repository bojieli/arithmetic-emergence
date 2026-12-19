from run import theory,measure
from pathlib import Path
import json
waves={}
for row in Path('split.txt').read_text().splitlines():
    m,_,e,p,n,y=row.split()
    waves.setdefault((int(m),float(e),int(p)),[]).append(float(y))
assert len(waves)==18
rows=[]
for m in (64,128):
    pred=[theory(m,0,p) for p in (1,5,3)]
    for e in [1e-4,1e-5,1e-6]:
        v=[measure(m,waves[m,e,p]) for p in (1,5,3)]
        z=dict(m=m,e=e,measured=v,predicted=pred,spread=max(v)-min(v),expected=max(pred)-min(pred),maximum=max(abs(a-b) for a,b in zip(v,pred)))
        print(m,e,z['spread'],z['expected'],z['maximum'])
        rows.append(z)
Path('split.json').write_text(json.dumps(rows,indent=1)+'\n')
