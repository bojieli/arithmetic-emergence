from pathlib import Path
from math import atan,sqrt
from model import slope
import json
cases=json.loads(Path('inputs.json').read_text())['cases']
pred=json.loads(Path('predictions.json').read_text())
observed=json.loads(Path('observed.json').read_text())
out=[]
for row in observed:
    i=row['i'];n=row['n']
    p=next(y for y in pred if y['n']==n and y['i']==i)
    c=next(y['c'] for y in cases if y['n']==n and y['i']==i)
    d,e=c['curvature'];s=c['width'];T=.2*c['steps']
    q=p['pred'][0]
    assert abs(q['rad']-sqrt(1+(d*T/s**2)**2))<1e-5
    assert abs(q['ax']-sqrt(1+(e*T/s**2)**2))<1e-5
    analytic=slope([atan(d*1.6*j/s**2)+.5*atan(e*1.6*j/s**2) for j in range(c['steps']//8+1)])
    assert abs(q['phase']-analytic)<1e-7
    z=dict(n=n,i=i,a=p['a'],s=p['s'],obs=row)
    for q in p['pred']:
        w=dict(failed=q['failed'],passed=False)
        if not q['failed']:
            diff={k:q[k]-row[k] for k in ('rad','ax','phase')}
            w.update(diff)
            w['passed']=abs(w['rad'])<=.10 and abs(w['ax'])<=.10 and abs(w['phase'])<=.001
        z[q['mode']]=w
    out.append(z)
    if n==90:print(i,p['a'],row,z['plane'])
Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
