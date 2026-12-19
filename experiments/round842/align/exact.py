from align import *
from ensemble import Vblocks,project,moves,U,V,M,mu,operator
from cell import I,G
inv=np.argmin(moves,axis=1)
assert np.all(moves[np.arange(N),inv]==0)
def canonical(v):
    m=np.array([np.roll(p,-i)for p in (v,v[::-1]) for i in range(len(v))])
    return min(tuple(x) for x in moves[m,inv[m[:,0],None]])
def enumerate_words(n):
    S=np.array(list(product(range(4),repeat=n)))
    m=np.zeros((len(S),n+1),int)
    for j in range(n):m[:,j+1]=idx[S[:,j],m[:,j]]
    m=m[m[:,-1]==0,:-1]
    reps=np.array(sorted(set(canonical(v)for v in m)))
    print('closed words, representatives',len(m),len(reps))
    return reps
def branch(v,h):
    pieces=[]
    for V0 in Vblocks:
        m=V0[:,0]@M@V0[:,0]
        pieces.append(operator(T[v],h,m,V0))
    return pieces
def calc(h,words):
    E=np.array([operator(T[p],h,0,U[:,:1])[0,0] for p in words])
    best=np.argmin(E);p=words[best]
    print('h',h,'energy',E[best],'next distinct gap',min(E[E>E[best]+1e-11])-E[best],'ties',sum(E<E[best]+1e-11),'optimal',p)
    m=branch(p,h)
    lam=np.concatenate([np.linalg.eigvalsh(k) for k in m])
    base=lam[0]
    assert abs(base-E[best])<1e-9
    mW=next(k for v,k in zip(Vblocks,m) if np.isclose(v[:,0]@M@v[:,0],mu))
    # K_y = V.T R V K_x V.T R.T V when coefficient sequence composed with g->r*g
    deltas=[]
    for r in range(N):
        R=V.T@V[moves[r]]
        assert np.max(abs(R.T@R-np.eye(len(R))))<1e-9
        D=R@mW@R.T
        gap=np.linalg.norm(D-mW,'fro')/base/np.sqrt(mW.shape[0])
        deltas.append(gap)
    for r in [0,np.argmax(deltas)]:
        q=moves[p,r]
        m2=branch(q,h)
        for V0,A,B in zip(Vblocks,m,m2):
            R=V0.T@V0[moves[r]]
            assert np.max(abs(R@A@R.T-B))<1e-8
        assert abs(m2[0][0,0]-base)<1e-9
        for x in [1,.5,0]:
            f=[x*a+(1-x)*b for a,b in zip(m,m2)]
            lam=np.concatenate([np.linalg.eigvalsh(v) for v in f])
            err=np.sqrt(lam/base)-1
            W0=next(k for v,k in zip(Vblocks,f) if np.isclose(v[:,0]@M@v[:,0],mu))
            y=project(W0,np.sqrt(base))
            print('r',r,'cos²',x,'W mismatch',deltas[r],'W spread',y[3],'worst',max(abs(err)),'allRMS',np.sqrt(np.mean(err**2)))
if __name__=='__main__':
    n=8
    w=enumerate_words(n)
    print('min gap bound',T.min()*4*np.sin(np.pi/n)**2/.25**2,'max mass',np.linalg.eigvalsh(M)[-1])
    for h in [0,.04,.25]:calc(h,w)
