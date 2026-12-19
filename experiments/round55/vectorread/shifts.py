"""Sparse permutation checks for commuting and noncommuting propagation operators."""
from collections import Counter
from symmetry import step
from itertools import product
def translate(s,j,n):
    x,z=s
    e=tuple(n*int(k==j) for k in range(3))
    # In a side 15 periodic box the connection uses x modulo 5.
    _,w=step(x,z,e)
    return tuple((x[i]+e[i])%15 for i in range(3)),w
def commutator(s,j,L):
    out=Counter()
    for k in range(3):
        for n in (-L,L):
            out[translate(translate(s,j,1),k,n)]+=1
            out[translate(translate(s,k,n),j,1)]-=1
    return sum(x*x for x in out.values())
def verify():
    counts={}
    for L,want in ((1,8),(5,0)):
        values=[commutator((x,(2,3,4)),j,L) for j in range(3) for x in product(range(5),repeat=3)]
        assert min(values)==max(values)==want
        counts[L]=dict(trials=len(values),min_norm_squared=min(values),max_norm_squared=max(values))
    return counts
if __name__=='__main__':print(verify())
