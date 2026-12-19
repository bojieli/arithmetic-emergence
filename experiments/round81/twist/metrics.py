"""Common functions for paired response, label interactions, and twist controls."""
import math,itertools,statistics
from array import array
from pathlib import Path
K=.20890894205034952
P=range(5);allpairs=list(itertools.product(range(-1,5),repeat=2))
pairs=list(itertools.product(P,repeat=2))
nonzero=[k for k in pairs if 0 not in k]
factors=[4*math.pi*(1+.04*K)*.2*(j+30) for j in range(61)]
def rms(X):
    L=list(X);return math.sqrt(math.fsum(v*v for v in L)/len(L))
def norm(X):
    return dict(rms=rms(X),max=max(map(abs,X)))
def vector(*xs):
    return [math.fsum(c*row for (c,_),row in zip(xs,vals)) for vals in zip(*(x for _,x in xs))]
def diff(x,y):return [a-b for a,b in zip(x,y)]
def joint(T,a,b):return vector((1,T[a,b]),(-1,T[a,-1]),(-1,T[-1,b]),(1,T[-1,-1]))
def contrast(T):return vector((.25,T[1,1]),(-.25,T[1,2]),(-.25,T[2,1]),(.25,T[2,2]))
def profiles(A,B):
    return {k:diff(A[k],B[k]) for k in A}
def pooled(T,keys):
    return norm([x for k in keys for x in T[k]])
def summarize(T):
    J={k:joint(T,*k) for k in pairs}
    C=contrast(T)
    return dict(active=pooled(T,pairs),nonzero=pooled(T,nonzero),joint=pooled(J,pairs),joint_nonzero=pooled(J,nonzero),
                A=pooled(T,[(a,-1) for a in P]),B=pooled(T,[(-1,b) for b in P]),none=norm(T[-1,-1]),
                even_contrast=norm(C))
def ratios(r,t0,t1):
    return [f*math.fsum(r[j+t*61] for t in range(t0,t1))/(t1-t0) for j,f in enumerate(factors)]
def reflect(T,k):
    a,b=k
    return T[a,(-b)%5 if b>=0 else -1]
def compare(profiles_q):
    R=profiles_q
    D={q:profiles(R[q],R[1]) for q in (0,2)}
    floor=summarize({k:diff(reflect(R[4],k),R[1][k]) for k in allpairs})
    M=max(abs(x) for q in R for a in range(-1,5) for x in diff(R[q][a,-1],R[1][a,-1]))
    ctl={name:max(1e-8,20*max(floor[name]['rms'],M)) for name in floor}
    result=dict(symmetry=floor,neutral_max=M,threshold=ctl)
    for q in D:
        stats=summarize(D[q])
        result[str(q)]=dict(metrics=stats,detected={k:s['rms']>ctl[k] for k,s in stats.items()})
    # Same decoded class, after compensating for twist coefficient.
    recoded={k:diff(R[2][k[0],(2*k[1])%5 if k[1]>=0 else -1],R[1][k]) for k in allpairs}
    result['recoded']=summarize(recoded)
    return result
def axial(T):
    rows={k:T[k] for k in ((1,1),(1,2),(2,1),(2,2))}
    same=[];other=[]
    for u,v in itertools.combinations(rows,2):
        (same if (u[0]==u[1])==(v[0]==v[1]) else other).append(rms(diff(rows[u],rows[v])))
    return dict(contrast=norm(contrast(T)),max_within=max(same),min_between=min(other),
                max_sign_difference=max(abs(x) for a,b in nonzero for x in diff(T[a,b],T[(-a)%5,b])))
def read(name,n):
    import sys
    d=array('d')
    with open(name,'rb') as f:
        d.fromfile(f,n)
        assert not f.read()
    if sys.byteorder!='little':d.byteswap()
    return d
