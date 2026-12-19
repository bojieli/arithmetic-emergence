import numpy as np
from itertools import product
def graph(n=625):
    dims=(5,5,5,5) if n==625 else (5,1,5,1)
    V=list(product(*map(range,dims)))
    I={v:i for i,v in enumerate(V)}
    def idx(x,y,z,w):
        return I[x%5,y%dims[1],z%5,w%dims[3]]
    M=np.zeros((len(V),len(V)))
    for i,(x,y,z,w) in enumerate(V):
        for j in [idx(x+1,y,z,w),idx(x,y+1,z+x,w),idx(x,y,z,w+1)]:
            M[i,i]+=.125;M[j,j]+=.125;M[i,j]-=.125;M[j,i]-=.125
    return np.asarray(V),M
def perm(V):
    look={tuple(v):i for i,v in enumerate(V)}
    X,Y,Z,W=V.T
    def row(x,y,z,w):
        return np.array([look[r] for r in zip(x%5,y%5,z%5,w%5)])
    T=[row(X+1,Y,Z+Y,W),row(X,Y+1,Z,W),row(X,Y,Z+1,W),row(X,Y,Z,W+1)]
    P=[row(-X,Y,-Z,W),row(X,-Y,-Z,W),row(X,Y,Z,-W),row(Y,X,X*Y-Z,W)]
    return T,P
def count(perms,n,diag):
    # label all components at once, propagate smallest representative by generators
    v=np.arange(n) if diag else np.arange(n*n).reshape(n,n)
    if not diag:v=np.minimum(v,v.T)
    while True:
        w=v
        for g in perms:w=np.minimum(w,w[g] if diag else w[np.ix_(g,g)])
        if np.array_equal(w,v):return len(np.unique(w))
        v=w
def common(M,b):
    return np.eye(len(M))+b*M
def case(name,M,B):
    m,U=np.linalg.eigh(M)
    z=np.unique(np.round(m,10))
    allslopes=[]
    for l in z:
        basis=U[:,abs(m-l)<1e-9]
        r=np.linalg.eigvalsh(basis.T@B@basis)
        allslopes.extend(r)
        if l<.18:print('  mass²',l,'n',len(r),'slope range',r.min(),r.max())
    print(name,'front speed',np.sqrt(np.linalg.eigvalsh(B)[[0,-1]]),'small k slopes',min(allslopes),max(allslopes))
    for k in [.02,.3]:
        target=np.linalg.eigvalsh(M+k*k*B)
        dev=np.max(abs((target-m)/k**2-1))
        print('  k',k,'max sorted deviation vs canonical /k²',dev)
if __name__=='__main__':
    V,M=graph()
    T,P=perm(V)
    for g in T+P:assert np.array_equal(M,M[np.ix_(g,g)])
    for tag,G in [('T',T),('P',P),('T+P',T+P)]:
        print(tag,'sym bilinear, with signs',count(G,len(M),False),count(G,len(M),True))
    N=len(M)
    h=np.arange(N)
    print('vertex stabilizer orbits linked to w, x,y hops',count([np.array([0,1,2]),np.array([1,0,2])],3,True))
    diag=1+.3*np.cos(2*np.pi*V[:,3]/5)
    for g in P:assert np.allclose(diag,diag[g])
    for name,B in [('canonical',np.eye(N)),('point-only',np.diag(diag)),('graph-coupled',common(M,1.))]:
        print(name)
        case(name,M,B)
        S=np.ones(N);S[0]=-1
        print('one-flip residual',abs(B-S[:,None]*B*S[None,:]).max(),'translation residual',max(abs(B-B[np.ix_(g,g)]).max() for g in T))
    # Full independent sign and graph symmetries, nonlinear stiffness
    rng=np.random.default_rng(484)
    X=rng.normal(size=N)
    def B(x,scaled=False,eps=0.):
        return np.eye(N)+x[:,None]*M*x[None,:]/(np.mean(x*x)+eps if scaled else 1.)
    for scaled in [False,True]:
        print('scaled',scaled,'max sign error',abs(B(S*X,scaled)-S[:,None]*B(X,scaled)*S[None,:]).max(),
          'max permutation error',max(abs(B(X[g],scaled)-B(X,scaled)[np.ix_(g,g)]).max() for g in T+P),
          'scale discrepancy',abs(B(2*X,scaled)-B(X,scaled)).max(),
          'near origin path discrepancy',abs(B(X*1e-8,scaled)-B(X[::-1]*1e-8,scaled)).max())
    print('impact on phase clocks; v, canon, m1, m2, ratio')
    l=np.unique(np.round(np.linalg.eigvalsh(M),12))[1:3]
    for v in [.1,.3,.5,.8]:
        c=np.sqrt(1-v*v/(1+l))
        print(v,np.sqrt(1-v*v),*c,c[1]/c[0])
