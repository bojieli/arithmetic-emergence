import local
from cell import *
from decimal import Decimal as D
s=[local.a2/2]*5
m,n=(local.moments(r,s,0) for r in (1,2))
terms=[(x-y)*(-16)**k/factorial(2*k) for k,(x,y) in enumerate(zip(m,n))]
limit=sum(terms)
derivative=sum(-2*k*x for k,x in enumerate(terms))
# If p is constant at every tick, a2 multiplies free and perturbed operators equally.
z=json.loads(Path('forecast.json').read_text())
out={}
for d in (1,2,3,4,6,12,24,48,96):
 y=z[str(d)]
 x=dict(value_error=y['value']-float(limit),slope_error=y['slope']-float(derivative))
 if d>=2 and d%2==0 and d//2 in out:
  for k in ('value','slope'):x[k+'_order']=log2(abs(out[d//2][k+'_error']/x[k+'_error']))
 out[d]=x
print(limit,derivative,out[96])
Path('limit.json').write_text(json.dumps(dict(value=str(limit),slope=str(derivative),rows=out),indent=1))
