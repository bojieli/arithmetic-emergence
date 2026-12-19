from rank import *
from itertools import combinations_with_replacement,combinations
from fractions import Fraction
def exact_rank(rows):
    basis={}
    for row in rows:
        r=[Fraction(x) for x in row]
        while any(r):
            k=next(i for i,x in enumerate(r) if x)
            if k not in basis:
                basis[k]=[v/r[k] for v in r]
                break
            r=[u-r[k]*v for u,v in zip(r,basis[k])]
    return len(basis)
def brute(n,G):
    terms={}
    for t in combinations_with_replacement(range(n),4):
        rep=min(tuple(sorted(p[i] for i in t)) for p in G)
        terms.setdefault(rep,[]).append(t)
    rr=Counter()
    rows={}
    for column,orbit in enumerate(terms.values()):
        for t in orbit:
            for idx in range(4):
                if t[idx]!=0:continue
                rest=t[:idx]+t[idx+1:]
                for k in range(4):
                    for s in combinations(rest,k):
                        r=rows.setdefault(s,[0]*len(terms))
                        r[column]+=1
    null=[]
    for k in range(4):
        null.append(len(terms)-exact_rank(r for s,r in rows.items() if len(s)<=1 or len(set(s))<=k))
    print('exact',null)
    assert null==dims(cycles(G))
for n in [7,8,9]:
    for signs in [[1],[1,-1]]:
        brute(n,[(a*np.arange(n)+i)%n for a in signs for i in range(n)])
