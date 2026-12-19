"""Verify offset budget using an actual random field and numerical quadrature."""
from audit import *
from math import inf
def test():
    rng=Random(1234321)
    w=Q([rng.uniform(-10,10) for _ in links])
    s=T(P([rng.uniform(-3,3) for _ in links]))
    m=[.5*fsum((K if k<6 else 1.)*(w[i]-w[j])**2 for k,j in enumerate(row))
       for i,row in enumerate(links)]
    d=dot(w,L(w))
    pairs=[(s[i],sum(m[i:i+5])/d) for i in range(0,len(s),5)]
    def b(x):return x/sqrt(1+x*x)
    U=8.
    exact=fsum(a*(b(x+U)-b(x-U)) for x,a in pairs)
    tail=fsum(a*(2-b(x+U)+b(x-U)) for x,a in pairs)
    assert abs(exact+tail-2)<1e-13
    out=[]
    for n in [48,96,192,384]:
        h=2*U/n
        quad=fsum(a*h*fsum((1+(x-U+(j+.5)*h)**2)**(-1.5) for j in range(n)) for x,a in pairs)
        out.append(dict(n=n,finite_integral=quad,corrected=quad+tail,error=abs(quad-exact)))
    assert out[-1]['error']<1e-6
    return dict(exact_budget=2,tail=tail,normalized_by='gamma times wLw sum',quadrature=out)
if __name__=='__main__':
    x=test()
    Path('bound.json').write_text(json.dumps(x,indent=1)+'\n')
    print(x)
