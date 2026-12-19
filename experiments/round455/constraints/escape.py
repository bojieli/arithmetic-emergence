from graph import *
def rankmod(m,p):
    m=m.copy()
    r=0
    for j in range(m.shape[1]):
        nonzero=np.where(m[r:,j]%p!=0)[0]
        if not len(nonzero):continue
        u=r+nonzero[0]
        m[[r,u]]=m[[u,r]]
        m[r]=m[r]*pow(int(m[r,j]),-1,p)%p
        m[r+1:]=(m[r+1:]-m[r+1:,j,None]*m[r])%p
        r+=1
    return r
for d in range(4):
    B=np.rint(T*np.array([1,1,1,2**.5,2**.5,2**.5])[:,None,None]).astype(int)
    # enumerate powers by stars and bars
    p=[(a,b,d-a-b) for a in range(d+1) for b in range(d+1-a)]
    q=[(a,b,d+1-a-b) for a in range(d+2) for b in range(d+2-a)]
    A=np.zeros((len(p)+3*len(q),len(p)*6),dtype=np.int64)
    for j,r in enumerate(p):
        for t,H in enumerate(B):
            A[j,6*j+t]=np.trace(H)
            for i in range(3):
                for l in range(3):
                    v=tuple(r[u]+int(u==l) for u in range(3))
                    A[len(p)+3*q.index(v)+i,6*j+t]+=H[i,l]
    print('degree',d,'shape',A.shape,'rank modulo prime',rankmod(A,1000003))
rng=np.random.default_rng(455)
ns=rng.normal(size=(128,3))
ns/=np.linalg.norm(ns,axis=1,keepdims=True)
def test(k):
    D=symbol(k)@np.linalg.inv(S)
    M=moves(D)
    U,f,V=np.linalg.svd(M)
    P=U[:,:2]@U[:,:2].conj().T
    # scalar lattice Laplacian on the bond anchor cell
    l=4*np.sum(np.sin(.5*(e@k))**2)/4
    s=voig(np.outer(I[0],I[0]))
    t=voig(I)/np.sqrt(3)
    # for pure trace and directional perturbations use actual midpoint fields
    R=mat(k)@np.linalg.inv(S)
    g=R.conj().T@s
    tr=R.conj().T@t
    incompatible=np.linalg.norm(g-P@g)**2/np.linalg.norm(g)**2
    # wave at phase 1.35 started in sector
    y=U[:,0]*np.cos(1.35)+U[:,1]*np.sin(1.35)
    # response with reciprocal local coupling M, momenta generic vs projection of source
    local=np.linalg.norm(M.conj().T@s)**2/l
    return [np.sqrt(l)/np.linalg.norm(k),np.linalg.norm(D@y),incompatible,
            np.linalg.norm(P@tr)**2/np.linalg.norm(tr)**2,
            np.linalg.norm(P@g)**2/l,local]
print('h=|k| mean speed, max free violation, mean forbidden power, trace allowed, static projected, local, power')
last=None
for h in [.6,.3,.15,.075,.0375,.01875,.009375]:
    vals=np.array([test(h*n) for n in ns])
    z=vals.mean(axis=0)
    z[1]=vals[:,1].max()
    print(h,*['%.7g'%v for v in z],np.log2(last/z[-1]) if last else '-')
    last=z[-1]
