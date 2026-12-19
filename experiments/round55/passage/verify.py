from pathlib import Path
import json,math
from launch import args
local=json.load(open('local.json'));data=json.load(open('results.json'))['runs']
assert len(local)==3 and len(data)==36
rows=[]
for z in local:
    d=z['axis']
    q=next(a for a in data if a['axis']==d and a['tick']==3 and a['aperture']=='moving')
    err=max(abs(float(y)-u) for r,s in zip(z['responses'],q['responses']) for y,u in zip(r,s))
    p=args(d,False)
    offset=.2*math.hypot(p[1]-p[4],p[2]-p[5])
    rows.append(dict(axis=d,center=p[1:3],fixed_offset=offset,max_gpu_stencil_error=err,background_stencil_error=z['gpu_bg'],peak_range=q['absolute']['peak_range']))
    assert err<2e-12
    for t in z['tests']:
        q=t['absolute']
        if 0 in t['signs'] or t['mode'] in ('linear','long'):assert q['abstain']==25
        elif t['mode']=='flat':assert q['nonzero']==0 and q['correct']==9
        else:assert q['correct']==25
print(rows)
Path('checks.json').write_text(json.dumps(rows,indent=2)+'\n')
