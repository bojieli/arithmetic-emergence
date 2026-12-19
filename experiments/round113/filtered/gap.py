"""Exact determinant over Z[z, x^(±1), y^(±1), t]/Phi_5(t).
Use sparse monomials and permutation expansion. No numerical diagonalization.
"""
from itertools import permutations
from fractions import Fraction as F
from math import sqrt
from collections import defaultdict
from pathlib import Path
import json
K=F('0.20890894205034952')
C=12*(1+K)
def determinant(r):
    s=defaultdict(int)
    for p in permutations(range(5)):
        sign=(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
        a=[(sign,0,0,0,0)]
        for i,j in enumerate(p):
            if j==i:b=[(1,1,0,0,0),(-1,0,0,1,r*i),(-1,0,0,-1,-r*i)]
            elif (j-i)%5==1:b=[(-1,0,1,0,0)]
            elif (j-i)%5==4:b=[(-1,0,-1,0,0)]
            else:break
            a=[(c*d,k+l,q+w,h+f,(t+u)%5) for c,k,q,h,t in a for d,l,w,f,u in b]
        else:
            for c,k,q,h,t in a:
                if t==4:
                    for u in range(4):s[k,q,h,u]-=c
                else:s[k,q,h,t]+=c
    result={m:c for m,c in s.items() if c}
    target={(5,0,0,0):1,(3,0,0,0):-10,(1,0,0,0):15,(0,5,0,0):-1,(0,-5,0,0):-1,
            (0,0,5,0):-1,(0,0,-5,0):-1}
    if r==1:target.update({(1,0,0,0):20,(1,0,0,2):5,(1,0,0,3):5})
    else:target.update({(1,0,0,2):-5,(1,0,0,3):-5})
    assert result==target,(result,target)
    return sorted([*key,v] for key,v in result.items())
def compute():
    determinants=[determinant(j) for j in (1,2)]
    lo,hi=F('2.96644798914337'),F('2.96644798914338')
    def test(z):
        # determine sign of z^5 -10 z^3 + (35-5 sqrt(5))/2 z - 4
        a=z**5-10*z**3+F(35,2)*z-4
        assert a>0
        return a*a-5*(F(5,2)*z)**2
    assert test(lo)<0<test(hi)
    assert lo**2>6
    l=K*(4-hi)
    multiplier2=C*C/(4*l*(C-l))
    conservative=F('4.12923')
    assert conservative**2>multiplier2
    return dict(determinants=determinants,bracket=list(map(str,(lo,hi))),spectrum_lb=float(l),
           multiplier=sqrt(multiplier2),ratio_floor=float(1-F('.002')*conservative))
if __name__=='__main__':
    d=compute();print(d)
    Path('gap.json').write_text(json.dumps(d,indent=1)+'\n')
