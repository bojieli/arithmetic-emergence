"""Exhaustive finite group test of reusable multiplication, independent of parent scripts.
Python 3.10+ standard library. No floating point.
"""
import itertools, collections, json
from pathlib import Path
if not __debug__: raise RuntimeError('Do not disable assertions')

def explore(q):
    def m(A,B):
        return tuple((A[i]*B[j]+A[i+1]*B[j+3]+A[i+2]*B[j+6])%q
                     for i in (0,3,6) for j in range(3))
    def det(g):
        a,b,c,d,e,f,h,i,j=g
        return (a*(e*j-f*i)-b*(d*j-f*h)+c*(d*i-e*h))%q
    G=[g for g in itertools.product(range(q),repeat=9) if det(g)]
    I=(1,0,0,0,1,0,0,0,1)
    def T(i,j,a=1):
        x=list(I);x[i*3+j]=a;return tuple(x)
    def C(a):return T(0,2,a)
    U=[(1,a,b,0,1,c,0,0,1) for a,b,c in itertools.product(range(q),repeat=3)]
    def inv(g):
        if g in inverses:return inverses[g]
        a,b,c,d,e,f,h,i,j=g
        z=pow(det(g),-1,q)
        r=tuple(z*x%q for x in (e*j-f*i,c*i-b*j,b*f-c*e,f*h-d*j,a*j-c*h,c*d-a*f,d*i-e*h,b*h-a*i,a*e-b*d))
        assert m(g,r)==m(r,g)==I
        inverses[g]=r;inverses[r]=g;return r
    inverses={}
    def comm(x,y):return m(m(x,y),m(inv(x),inv(y)))
    def conj(g,x):return m(m(g,x),inv(g))
    # Compute U-double cosets and exact set-valued multiplication table.
    cosets=[];owner={};reps=[]
    for g in [I]+G:
        if g in owner:continue
        cls={m(m(a,g),b) for a in U for b in U}
        assert all(x not in owner for x in cls)
        for x in cls:owner[x]=len(cosets)
        cosets.append(sorted(cls));reps.append(g)
    assert set(owner)==set(G)
    assert len(G)==(q**3-1)*(q**3-q)*(q**3-q**2)
    table=[[{owner[m(m(a,u),b)] for u in U} for b in reps] for a in reps]
    def saturate(S):
        used=set();todo=set(S)
        while todo:
            i=todo.pop()
            used.add(i)
            for j in used:
                todo.update(table[i][j]-used)
                todo.update(table[j][i]-used)
        return frozenset(used)
    groups={frozenset({0})};todo=list(groups)
    while todo:
        H=todo.pop()
        for i in set(range(len(cosets)))-H:
            larger=saturate(H|{i})
            if larger not in groups:groups.add(larger);todo.append(larger)
    records=[]
    # Inspect only the normal closure of the marked unit to decide possibility.
    # Do not assume a coordinate routing formula, a failed cut, or a matrix pattern.
    for H in sorted(groups,key=lambda h:(len(h),sorted(h))):
        elements=[x for i in sorted(H) for x in cosets[i]]
        orbit={}
        for g in elements:orbit.setdefault(conj(g,C(1)),g)
        abelian=True;witness=None
        for x,y in itertools.product(orbit,repeat=2):
            if m(x,y)==m(y,x):continue
            abelian=False
            g,h=orbit[x],orbit[y]
            if comm(x,y)!=C(1):continue
            if all(comm(conj(g,C(a)),conj(h,C(b)))==C((a*b)%q)
                   for a,b in itertools.product(range(q),repeat=2)):
                witness=[g,h];break
        # Disjoint exhaustive certificates required. Failure neither assumed nor skipped.
        assert abelian != bool(witness)
        # Distinct second computation by reachability, with no use of the certificate.
        connected=all(any(g[3*i+j] for g in elements for i in range(k,3) for j in range(k))
                      for k in (1,2))
        full=all(owner[T(i,j)] in H for i in range(3) for j in range(3) if i!=j)
        assert connected==full==bool(witness)
        records.append(dict(order=len(elements),cosets=sorted(H),orbit_size=len(orbit),
                            commuting=abelian,witness=witness,cuts_pass=connected,elementary=full))
    supported={tuple(r['cosets']):bool(r['witness']) for r in records}
    enabled=sum(len(cosets[i]) for i in range(len(reps)) if supported[tuple(sorted(saturate({0,i})))])
    # Every ordered pair of extra matrices also counted by its generated group.
    enabled_pairs=sum(len(cosets[i])*len(cosets[j]) for i,j in itertools.product(range(len(reps)),repeat=2)
                      if supported[tuple(sorted(saturate({0,i,j})))])
    return dict(q=q,GL=len(G),double_cosets=len(reps),overgroups=len(records),
                supported_groups=sum(supported.values()),enabled_single=enabled,enabled_pairs=enabled_pairs,
                blocked_pairs=len(G)**2-enabled_pairs,records=records,representatives=reps)
if __name__=='__main__':
    out=[explore(q) for q in (2,3)]
    for r in out:print({k:v for k,v in r.items() if k not in ('records','representatives')})
    Path(__file__).with_name('closure.json').write_text(json.dumps(out,indent=2)+'\n')
