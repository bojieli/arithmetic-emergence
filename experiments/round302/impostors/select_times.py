from core import *
from itertools import product,combinations
family=list(product(range(5),repeat=5))
classes=Counter(canon(f) for f in family)
ref=canon(range(5))
assert sum(classes.values())==3125 and classes[ref]==20
orig=json.loads(Path('original.json').read_text())
times=list(range(4,65,4))
rows={}
mref=list(moments(tuple(map(int,ref)),249))
first={}
for tag in classes:
 m=list(moments(tuple(map(int,tag)),249))
 first[tag]=next((i for i,(p,r) in enumerate(zip(m,mref)) if p!=r),None)
 rows[tag]={t:score(m[:N+1],t) for t in times}
others=[k for k in classes if k!=ref]
dist={k:{t:abs(rows[k][t]-rows[ref][t]) for t in times} for k in others}
assert all(float(rows[ref][t])==orig['returns'][str(t)][ref] for t in times)
def gap(tt):return min(max(v[t] for t in tt) for v in dist.values())
def best(n):
 choices=[(t,) for t in times] if n==1 else [(56,)+x for x in combinations([t for t in times if t!=56],n-1)]
 scores={u:gap(u) for u in choices}
 t=max(choices,key=scores.get)
 margin=scores[t]
 assert all(margin==v or margin-v>F(1,10**40) for v in scores.values())
 return dict(times=list(t),gap=float(margin),radius=float(margin/2),ties=sum(v==margin for v in scores.values()))
freeze=orig['gaps']['56']/2
impostors=[k for k in others if float(dist[k][56])<=freeze]
near=sorted(others,key=lambda k:dist[k][56])
print('classes',len(classes),'first',Counter(first.values()),'impostors',len(impostors),sum(classes[k] for k in impostors))
print('closest',[(k,float(dist[k][56]),classes[k]) for k in near[:5]])
plans={'frozen':dict(times=[56],radius=freeze),'retuned':dict(times=[56],radius=float(gap((56,))/2))}
for n in (1,2,3):plans[str(n)]=best(n)
print(plans)
r=dict(classes=classes,first=first,ref=ref,values={k:{t:float(v) for t,v in row.items()} for k,row in rows.items()},impostors=impostors,plans=plans)
Path('plan.json').write_text(json.dumps(r,indent=1))
