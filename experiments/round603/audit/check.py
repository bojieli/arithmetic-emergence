import numpy as np
from fractions import Fraction as F
from itertools import product

def matrices(nw):
    V=np.array(list(product(range(5),range(5),range(5),range(nw))))
    n=len(V)
    def code(v):
        return v%[5,5,5,nw]@[25*nw,5*nw,nw,1]
    indices=[]
    for sign in (1,-1):
        for j in [0,1,3]:
            u=V.copy()
            u[:,j]+=sign
            if j==1:u[:,2]+=sign*V[:,0]
            indices.append(code(u))
    lap=6*np.eye(n,dtype=int)-np.eye(n,dtype=int)[indices].sum(0)
    return V,lap

def exact():
    V,L=matrices(1)
    n=len(V)
    # solve Krylov recurrence over Q on a single orbit
    p=[np.eye(n,dtype=int)[0].astype(object)]
    for _ in range(14):p.append(L@p[-1])
    A=[[F(x) for x in row] for row in zip(*p)]
    for k in range(14):
        j=next(i for i in range(k,n) if A[i][k])
        A[j],A[k]=A[k],A[j]
        A[k]=[x/A[k][k] for x in A[k]]
        for i in range(n):
            if i!=k:A[i]=[x-A[i][k]*y for x,y in zip(A[i],A[k])]
    co=[-A[i][-1] for i in range(14)]+[F(1)]
    assert all(x.denominator==1 for x in co)
    assert not np.any(np.array(co,dtype=object)@np.array(p))
    print('annihilator of 8M, ascending',list(map(int,co)))
    P=np.array([int(x)*pow(8,i-14,61)%61 for i,x in enumerate(co)])
    def divide(P,s):
        tmp=P.copy()
        for j in range(len(P)-1,0,-1):tmp[j-1]=(tmp[j-1]+s*tmp[j])%61
        return tmp[1:],int(tmp[0])
    l=13
    Q,r=divide(P,l)
    U,r1=divide(Q,l)
    d=divide(U,l)[1]
    assert not r and not r1 and d
    print('61: double root, residual denominator',l,d)
    for shift in (0,33,21):
        r2=divide(P,4*l-shift)[1]
        r3=divide(P,l-shift)[1]
        assert r2 and (r3 or not shift)
        print('shift, P(4a-shift), P(a-shift)',shift,r2,r3)
    def col(poly):
        v=np.zeros(n,dtype=int)
        for c in reversed(poly):
            v=L@v*pow(8,-1,61)%61
            v[0]=(v[0]+c)%61
        return v
    x=col(Q)*n*pow(d,-1,61)%61
    Z,e=divide(P,4*l)
    w=-6*l*col(Z)*pow(e,-1,61)%61
    w[0]+=1
    residue=int((x*x)@w%61)
    print('weighted residue',residue)
    assert residue==49

def port(nw):
    V,L=matrices(nw)
    n=len(V)
    M=L/8
    ev,U=np.linalg.eigh(M)
    levels,ix,mult=np.unique(ev.round(9),return_index=True,return_counts=True)
    levels=np.array([ev[j:j+m].mean() for j,m in zip(ix,mult)])
    levels[0]=0
    K=np.array([n*U[:,j:j+m]@U[0,j:j+m] for j,m in zip(ix,mult)])
    a,b=levels[1:3]
    h=(5+np.sqrt(5))/16
    f=lambda z:(z+2*a)/(z-4*a)
    T=K@(K[1]**2)/n
    t=T[2]
    S=T@f(levels)
    r=(S-10*f(0)-t*f(b))/f(h)
    theta=np.arccos((t-20)/50)
    phi=np.arccos(r/20)
    print('N, native T and S, implied high coefficient, angles',n,t,S,r,theta,phi)
    # Assign the charged bands directly from 5x5 Harper matrices.
    g=(2-2*np.cos(2*np.pi*np.arange(5)/5))/8
    J=np.roll(np.eye(5),1,axis=1)
    harper=[np.linalg.eigvalsh((4*np.eye(5)-J-J.T-2*np.diag(np.cos(2*np.pi*c*np.arange(5)/5)))/8) for c in range(5)]
    energy=np.array([g[x]+g[y]+g[w] if not c else harper[c][x*pow(int(c),-1,5)%5]+g[w] for x,y,c,w in V])
    np.testing.assert_allclose(np.sort(energy),ev,atol=1e-13)
    X,Y,C,W=V.T
    angles=np.where((X==0)&(W==0),np.where(C==2,theta,np.where(C==3,-theta,np.where((C==0)&(Y==2),phi,np.where((C==0)&(Y==3),-phi,0)))),0)
    D=np.exp(2j*np.pi*(V@V.T)/5)
    ph=np.exp(1j*angles)
    delta=(D@ph/n).real
    conv=(D*ph)@D.conj().T/n
    assert abs(conv.imag).max()<1e-11 and abs(conv.T@conv-np.eye(n)).max()<1e-11
    def test(port):
        weights=D.conj().T@port
        col=np.array([(D@(weights*(abs(energy-e)<1e-9))).real for e in levels])
        return col@(col[1]**2)/n
    Tmix=test(delta)
    Td=test(np.eye(n)[0])
    print('raw Abelian T,S',Td[2],Td@f(levels))
    print('mixed T,S',Tmix[2],Tmix@f(levels))
    print('delta overlap, distance, off-port norm, largest stray amplitude',delta[0],np.linalg.norm(delta-np.eye(n)[0]),np.linalg.norm(delta[1:]),abs(delta[1:]).max())
    print('largest full response difference, sum',max(abs(Tmix-T)),Tmix.sum())
    A=((D*energy)@D.conj().T/n).real
    def gap(p):
        return p@A@p-p**2@(A@p)
    d=A[0,0]
    G=gap(delta)
    print('native early moment, mixed, gap',d,d-G,G)
    def test_bound(p):
        assert abs(p@A@p-d)<1.e-10
        q=p[None,:]-np.eye(n)
        np.testing.assert_allclose(gap(p),.5*(p**2)@np.sum((q@A)*q,axis=1),atol=1e-12)
        return gap(p)
    test_bound(delta)
    # Nonorthogonal translates, matched calibrated single-port residues.
    rng=np.random.default_rng(603)
    lam,B=np.linalg.eigh(A)
    z=rng.normal(size=n)
    for j,m in zip(ix,mult):
        z[j:j+m]*=np.sqrt(m/n)/np.linalg.norm(z[j:j+m])
    print('generic mixed readout gap',test_bound(B@z))
    eps=52-t
    threshold=eps**2/(2*n*(4*mult[1]**2*mult[2]/a+mult[1]**3/b))
    print('m1, m2, lower gap for T by stability',mult[1],mult[2],threshold)
    np.testing.assert_allclose([Tmix[2],Tmix@f(levels)],[t,S],atol=2e-9,rtol=0)
    # Translate by any of the three commuting base generators.
    for j in [1,2,3]:
        k=V.copy();k[:,j]+=1
        idx=k%[5,5,5,nw]@[25*nw,5*nw,nw,1]
        assert np.array_equal(L[idx][:,idx],L)
exact()
for nw in (1,5):port(nw)
