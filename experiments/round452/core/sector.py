import json
from statistics import mean
from pathlib import Path
a,b=json.loads(Path('../../round442/box/snapshot.jsonl').read_text().splitlines()[-1])
d=[json.loads(l) for l in open('y1j38.jsonl') if l.strip()]
u=d.pop(0)
print('parameter differences',[(k,v,u[k]) for k,v in a.items() if v!=u[k]])
assert {k for k in a if u[k]!=a[k]}=={'NY','out'}
for start in range(0,20000,5000):
    g=[(r,s) for r,s in zip(d,b) if start<=r['t']<start+5000 and r.get('nl')==1 and s[4] and len(s[4])==1 and s[4][0][:3]==[192]*3]
    if len(g)<50:continue
    assert all(r['t']==s[0] for r,s in g)
    print(start,'J38 mean E25 NY1,5  Q1,5  total energy diff', *[round(mean(v),6) for v in zip(*[(r['Ec25'],s[4][0][7],r['N1']+r['N2'],s[1],s[2]-r['E']) for r,s in g])])
