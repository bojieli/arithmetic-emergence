"""Retrospective detector comparison on the unchanged round 49 trajectories."""
import math,cmath,json
from pathlib import Path
from run import filter_phase
params=json.load(open('results.json'))['stationary']
p=Path('../../round49/direction')
data={}
for row in (p/'validation.txt').read_text().splitlines():
    m,h,n,g,d,v,e,t,*q=map(float,row.split())
    r=data.setdefault((int(g),int(d),v,e),[])
    assert len(r)==t
    r.append(q)
rows=[]
for orig in json.load(open(p/'validation.json'))['runs']:
    g,d,v=[orig[k] for k in ('mode','axis','v')]
    ref=params[str(g)]
    obj=dict(mode=g,axis=d,v=v,original=all(q['binary'] for q in orig['samples']))
    for name in ('fixed','frequency'):
        m,b=ref[name]
        readings=[]
        for s in (1,-1):
            A,C=filter_phase(data[g,d,v,s*.003])
            q=[s*(a*cmath.exp(-1j*(m*c+b))).real for a,c in zip(A[60:],C[60:])]
            assert len(q)==299
            k=sum(a>0 for a in q);h=sum(a>.25 for a in q)
            readings.append(dict(sign=s,correct=k,robust=h,minimum=min(q),passed=k>=.99*299 and h>=.95*299))
        obj[name]=dict(samples=readings,passed=all(x['passed'] for x in readings))
    rows.append(obj)
    print(g,d,v,obj['original'],obj['fixed']['passed'],obj['frequency']['passed'],min(a['correct'] for a in obj['fixed']['samples']))
Path('replay.json').write_text(json.dumps(rows,indent=2)+'\n')
