import numpy as np
from itertools import product
rng = np.random.default_rng(446)
eye=np.eye(10)
H=np.zeros((10,4,4))
for row,(i,j) in enumerate(zip(*np.triu_indices(4))):
    H[row,i,j]=H[row,j,i]=1 if i==j else 2**-.5
def vec(h):
    return np.einsum('aij,ij->a',H,h)
def gauge(p):
    return np.array([vec(np.outer(p,v)+np.outer(v,p)) for v in np.eye(4)]).T
def sym(x,y):
    return (np.outer(x,y)+np.outer(y,x))/2

def basis(p):
    w,k=p[0],p[1:]
    A,B,C=H[:,0,0],H[:,0,1:],H[:,1:,1:]
    t=np.trace(C,axis1=1,axis2=2)
    q,r=B@k,C@k
    s=r@k
    iso=np.array([sym(A,A),sym(A,t),sym(t,t),B@B.T,np.einsum('aij,bij->ab',C,C)])
    return np.concatenate([w*w*iso,(k@k)*iso,
           [sym(q,q),sym(s,A),sym(s,t),r@r.T,w*sym(A,q),w*sym(t,q),w*(B@r.T+r@B.T)/2]])
def null(a,tol=1e-10):
    _,s,v=np.linalg.svd(a,full_matrices=False)
    return v[s<s[0]*tol].T
def family(ps):
    ward=np.concatenate([(basis(p)@gauge(p)).reshape(17,-1) for p in ps],axis=1).T
    print('Ward singular values',np.linalg.svd(ward,compute_uv=False))
    for tol in [1e-8,1e-10,1e-12]:
        print('tol',tol,'nullity',null(ward,tol).shape[1])
    return null(ward)
def kernel(p,c):
    return np.einsum('a,aij->ij',c,basis(p))
def coeff(V,b):
    # Set TT kinetic term to +1, spatial coefficient to -b.
    return V@np.linalg.solve(V[[4,9]],np.array([1.,-b]))
def tt(k):
    n=k/np.linalg.norm(k)
    a=np.eye(3)[np.argmin(abs(n))]
    u=np.cross(n,a)
    u/=np.linalg.norm(u)
    v=np.cross(n,u)
    return np.stack([vec(np.pad(h,((1,0),(1,0)))) for h in
                     [(np.outer(u,u)-np.outer(v,v))/np.sqrt(2),
                      sym(u,v)*np.sqrt(2)]],axis=1)
def static(c,k):
    p=np.r_[0,k]
    K=kernel(p,c)
    e=np.array([1.,0.,0.,0.])
    dust=vec(np.outer(e,e))
    beam=e.copy()
    beam[1:]=np.linalg.eigh(np.einsum('a,aij->ij',tt(k)[:,0],H)[1:,1:])[1][:,-1]
    light=vec(np.outer(beam,beam))
    h=-np.linalg.pinv(K,rcond=1e-10)@dust
    return np.array([h@dust*(k@k), h@light/(h@dust),np.linalg.norm(K@h+dust),
                     np.linalg.norm(gauge(p).T@light)])
def canonical():
    nodes=list(product(range(5),repeat=4))
    ix={x:i for i,x in enumerate(nodes)}
    M=np.zeros((625,625))
    for i,(x,y,z,w) in enumerate(nodes):
        for q in [(x+1,y,z,w),(x,y+1,z+x,w),(x,y,z,w+1)]:
            j=ix[tuple(a%5 for a in q)]
            M[i,i]+=1/8;M[j,j]+=1/8;M[i,j]-=1/8;M[j,i]-=1/8
    s=np.linalg.eigvalsh(M)
    print('Canonical kernel dimension',sum(abs(s)<1e-10),'next eigenvalue',s[1])
    eta=np.diag([-1,1,1,1])
    n=np.array([1,1,0,0])
    print('canonical light/dust',n@eta@n/eta[0,0])
def audit(c,b):
    errors=[]
    for k in held:
        p=np.r_[np.sqrt(b)*np.linalg.norm(k),k]
        G=gauge(p)
        t=tt(k)
        K=kernel(p,c)
        z=null(K)
        assert z.shape[1]==6
        P=z@z.T-G@np.linalg.pinv(G)
        errs=[np.linalg.norm(K@G),np.linalg.norm(P-t@t.T)]
        for delta in [-.01,.01]:
            q=p.copy()
            q[0]*=1+delta
            D=kernel(q,c)
            assert null(D).shape[1]==4
            errs.append(np.linalg.norm(t.T@D@t-np.eye(2)*(q[0]**2-b*(k@k))))
        st=static(c,k)
        errors.append(errs+list(st))
    results=np.array(errors)
    print('TT checks max',np.max(results[:,:4],axis=0))
    print('static response, light/dust, residual, light Ward',results[0,4:],
          'max spread',np.ptp(results[:,4:],axis=0))
    return results
np.set_printoptions(precision=9,suppress=True)
canonical()
V=family(rng.normal(size=(30,4)))
held=rng.normal(size=(40,3))
for b in [.5,1,2]:
    c=coeff(V,b)
    print('b',b,'coeffs',c)
    audit(c,b)
for b in [.31,.94,1.37,3.14]:
    c=coeff(V,b)
    r=audit(c,b)
    err=np.max(np.abs(r-np.array([0,0,0,0,b/2,1+1/b,0,0])))
    print('held-out b',b,'max error %.4g'%err)
    assert err<1e-9

eta=np.diag([-1.,1.,1.,1.])
def der(k,h):
    s=np.sin(k*h/2)
    return k if h==0 else 2*s*np.sqrt(1+s*s/3)/h
def matter(k,m2,h):
    d=der(k,h)
    return np.r_[-np.sqrt(m2+d@d),d]
def source(k,delta,m2,h,mismatch=0):
    a=matter(k,m2,h)
    d=matter(k+delta,m2+mismatch,h)
    u=eta@a
    v=eta@d
    T=vec(sym(u,v)-.5*eta*(u@d+m2))
    p=d-a
    q=np.r_[p[0],der(delta,h)]
    c=coeff(V,1.)
    def resid(G):
        return np.linalg.norm(G@np.linalg.pinv(G)@T)/np.linalg.norm(T)
    K=kernel(q,c)
    fit=np.linalg.norm(T-K@np.linalg.pinv(K,rcond=1e-10)@T)/np.linalg.norm(T)
    return np.array([resid(gauge(p)),resid(gauge(q)),fit])
ks=rng.uniform(-1.3,1.3,(80,3))
ds=rng.uniform(-.7,.7,(80,3))
for m2 in [0,.12919400135707612,.17274575140626]:
    last=None
    print('m²',m2,'RMS pair-adapted, single transfer, equation residual, order')
    for h in [0.,.8,.4,.2,.1,.05,.025]:
        rs=np.array([source(k,d,m2,h) for k,d in zip(ks,ds)])
        r=np.sqrt(np.mean(rs**2,axis=0))
        print(h,' '.join('%.5e'%v for v in r),'-' if not last else '%.4f'%np.log2(last/r[1]))
        if h:last=r[1]
        assert np.max(rs[:,0])<1e-9 and np.max(abs(rs[:,1]-rs[:,2]))<1e-9
    print('spurious cross-gap residual at h=0',np.median([source(k,d,m2,0,.129194001357)[0] for k,d in zip(ks,ds)]))
