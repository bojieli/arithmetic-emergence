"""Exact residue multiplication on overlapping mixed encodings, Python 3.10+."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from functools import lru_cache
from math import prod
import json

def build(p,e):
    q=p**e
    def v(x):
        t=0
        while x%p==0:t+=1;x//=p
        return t
    eta={x:F(2**v(x),(2**e-1)*(p-1)*p**(e-v(x)-1)) for x in range(1,q)}
    sigma={x:w/2 for x,w in eta.items()};sigma[0]=F(1,2)
    def add(out,x,value):
        out[x]=out.get(x,F(0))+value
    def state(x):return sigma if x==0 else {x:F(1)}
    def mix(a,b):
        out={}
        for x,w in a.items():
            for y,z in b.items():
                for k,r in kernel(x,y).items():add(out,k,w*z*r)
        return {k:r for k,r in out.items() if r}
    @lru_cache(None)
    def kernel(x,y):
        if x and y:return state(x*y%q)
        if not x and not y:return mix(eta,eta)
        t=mix(eta,state(x or y))
        return {k:2*z-t.get(k,F(0)) for k,z in sigma.items()}
    for x,y in product(range(q),repeat=2):
        w=kernel(x,y)
        assert sum(w.values())==1 and min(w.values())>=0
        assert mix(state(x),state(y))==state(x*y%q)
    return dict(p=p,e=e,q=q,checks=q*q,unit_mass=str(sigma[1]))

def main():
    rec=[build(p,e) for p in [2,3,5,7,11,13] for e in range(1,7) if p**e<=64]
    # Check CRT product decoding and the coordinate identity on small composite moduli.
    checks=0
    for n,m in [(4,3),(8,9),(16,5),(25,9)]:
        q=n*m
        assert len(set((x%n,x%m) for x in range(q)))==q
        for x,y in product(range(q),repeat=2):
            assert ((x*y%q)%n,(x*y%q)%m)==(x%n*(y%n)%n,x%m*(y%m)%m)
            checks+=1
    data=dict(prime_power=rec,checks=sum(r['checks'] for r in rec),crt_identities=checks)
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
