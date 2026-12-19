import numpy as np,json
from pathlib import Path
V=json.loads(Path('results.json').read_text())
fields=V['fit']['fields']
train=[x for x in V['rows'] if x['R']==16 and x['k']==0 and x['group']!='free']
hold=[x for x in V['rows'] if x['R']==20 and x['group'] not in ('free','control') and x['k']!=0]
rest=[x for x in V['rows'] if x['R']==20 and x['group']!='free' and x['k']==0]
def summary(err):return dict(median=float(np.median(err)),maximum=float(max(err)),under_1pct=sum(int(x<.01) for x in err))
def score(subset=fields,ridge=.1,data=train):
    target=np.array([x['metrics']['freq']-x['metrics']['scalar'] for x in data])
    X=lambda u:np.array([u['metrics'][key] for key in subset])
    A=np.array([X(x) for x in data]);s=A.std(axis=0);mu=A.mean(axis=0)
    A=(A-mu)/s
    b=np.linalg.solve(A.T@A+ridge*np.eye(len(subset)),A.T@(target-target.mean()))
    calc=lambda x:float(x['metrics']['scalar']+target.mean()+((X(x)-mu)/s)@b)
    match=lambda x:next(y for y in rest if y['group']==x['group'])
    ratio=[abs(calc(x)/calc(match(x))-x['ratios']['freq']) for x in hold]
    resterr=[abs(calc(x)/x['metrics']['freq']-1) for x in rest]
    mov=[abs(calc(x)/x['metrics']['freq']-1) for x in hold]
    return dict(ratio=summary(ratio),rest=summary(resterr),moving=summary(mov))
out=dict(full=score(),speed=summary([abs(x['ratios']['speed']-x['ratios']['freq']) for x in hold]),scalar_only=score(['s']),
         slope=score(['s','curv']),internal=score(['harmonic','reverse']),no_breathing=score(fields[:4]+['width']),
         offset=score([]),omit={f:score([g for g in fields if g!=f]) for f in fields},
         leave_training= {x['group']:score(data=[a for a in train if a!=x]) for x in train},
         penalty={str(r):score(ridge=r) for r in (.001,.01,.1,1,10)})
print('full',out['full'])
for k in ('scalar_only','slope','internal','no_breathing','offset'):print(k,out[k]['ratio'])
for k in ('omit','leave_training','penalty'):print(k,{a:round(b['ratio']['median'],6) for a,b in out[k].items()})
print('checks',max(x['metrics']['point_check'] for x in V['rows']))
json.dump(out,open('sensitivity.json','w'),indent=1)
