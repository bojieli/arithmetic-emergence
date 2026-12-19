"""Deterministic checks of winding certificates, including a zero between grid points."""
import cmath,math,json,itertools
from pathlib import Path
def grid(m,n,f,err=0):
    z=[cmath.exp(2j*math.pi*i/m) for i in range(m)]
    data={i:f(*(z[k] for k in i)) for i in itertools.product(range(m),repeat=n)}
    low=min(map(abs,data.values()))-err-n*math.pi/m
    if low<=0:return dict(certified=False,lower=low)
    deg=[]
    for j in range(n):
        values=[data[tuple(i if l==j else 0 for l in range(n))] for i in range(m)]
        ang=sum(cmath.phase(y/x) for x,y in zip(values,values[1:]+values[:1]))
        d=round(ang/math.tau)
        assert abs(ang-math.tau*d)<1e-10
        deg.append(d)
    k=sum(int(d!=0) for d in deg)
    return dict(certified=True,lower=low,winding=deg,ceiling=2**(1-k) if k else 1)
out={}
m=32
delta=.01; shots=50000
err=2*math.sqrt(math.log(4*m*m/delta)/shots)
for name,f,degs in [('sum',lambda x,y:x*y/2,[1,1]),('difference',lambda x,y:x*y.conjugate()/2,[1,-1]),
                    ('pass',lambda x,y:x,[1,0]),('blank',lambda x,y:.6,[0,0]),
                    ('offset',lambda x,y:.45*x*y+.1,[1,1]),
                    ('hidden_zero',lambda x,y:(x-cmath.exp(1j*math.pi/m))/2,None)]:
    result=grid(m,2,f,err)
    assert result.get('winding')==degs
    if degs is not None:assert result['lower']<=result['ceiling']
    out[name]=result
out['point_error']=err
out['three']=grid(48,3,lambda x,y,z:x*y*z/4)
assert out['three']['winding']==[1,1,1]
out['impossible']=grid(m,2,lambda x,y:.9*x*y,err)
assert out['impossible']['lower']>out['impossible']['ceiling']
Path('grid.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
