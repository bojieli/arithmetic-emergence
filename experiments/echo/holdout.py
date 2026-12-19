"""Retrospective prefix fit of two algebraic descriptions to decoded counts."""
import json, math
from pathlib import Path
v=json.load(open('spectrum.json'))['Poincare']['multiplicities']
def series(degrees):
    a=[1]+[0]*(len(v)-1)
    for d in degrees:
        for j in range(d,len(v)):a[j]+=a[j-d]
    return a
def fit(end):
    gens=[]
    for j in range(1,end):
        a=series(gens)
        assert a[j]<=v[j]
        gens.extend([j]*(v[j]-a[j]))
    return gens
g=fit(60);f=series(g);r=next(i for i,(x,y) in enumerate(zip(f,v)) if x!=y)
h=[x-(f[j-r] if j>=r else 0) for j,x in enumerate(f)]
result=dict(generators=g,first_mismatch=r,free_at_mismatch=f[r],observed=v[r],correct_free=sum(x==y for x,y in zip(f[61:],v[61:])),correct_relation=sum(x==y for x,y in zip(h[61:],v[61:])),tests=len(v)-61)
assert h==v
# Combining electric and magnetic traces with equal independent noise gives known noise in the first Fourier coefficient.
from echo import integral,scale
w=(integral(0,80,6)-integral(2,80,6))/80
result['order_sd_for_1e-5']=1e-5*math.sqrt(2/24000)*scale(80,6)/(12*w)
print(result)
Path('holdout.json').write_text(json.dumps(result,indent=2)+'\n')
