import numpy as np
from itertools import combinations,product
from math import comb
eye=np.eye(6)
e=np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]],float)
I=np.eye(3)
T=np.stack([np.outer(a,a) for a in I]+[(np.outer(a,b)+np.outer(b,a))/np.sqrt(2) for a,b in combinations(I,2)])
def voig(x):
    return np.einsum('aij,ij->a',T,x)
S=np.stack([voig(np.outer(d,d)) for d in e],axis=-1)
def symbol(k):
    # variable at starting vertex of positive bond, Fourier convention exp(ik.x)
    v=e@k
    return np.vstack([1+.5*np.expm1(-1j*v),-e.T*np.expm1(-1j*v)])
def mat(k):
    return S*np.exp(-.5j*(e@k))
def moves(C):
    r,n=C.shape
    if not r:return eye
    sets=np.array(list(combinations(range(n),r+1)))
    M=np.zeros((n,len(sets)),complex)
    for j in range(r+1):
        J=np.delete(sets,j,axis=1)
        M[sets[:,j],np.arange(len(sets))]=(-1)**j*np.linalg.det(C[:,J].transpose(1,0,2))
    return M
def geometry(k):
    n=k/np.linalg.norm(k)
    a=np.cross(n,I[np.argmin(abs(n))])
    a/=np.linalg.norm(a)
    b=np.cross(n,a)
    tt=np.stack([voig(np.outer(a,a)-np.outer(b,b)),voig(np.outer(a,b)+np.outer(b,a))],axis=1)/np.sqrt(2)
    shear=np.stack([voig(np.outer(n,x)+np.outer(x,n)) for x in (a,b)],axis=1)/np.sqrt(2)
    theta=np.pi/5
    R=I*np.cos(theta)+(1-np.cos(theta))*np.outer(n,n)+np.sin(theta)*(np.outer(b,a)-np.outer(a,b))
    return tt,shear,np.stack([voig(R@v@R.T) for v in T],axis=1)
def plane(Q,R):
    return (np.trace(Q.conj().T@R@Q)/2).real
def analyse(k,L=eye,W=None,F=None,eps=0,rows=(0,1,2,3)):
    # local cell variables y=L x, H=(y*W y + p*p)/2
    Z=np.linalg.inv(L)
    C=symbol(k)[list(rows)]@Z
    M=moves(C)
    if F is not None:M=M*F
    denom=np.linalg.norm(C)*np.linalg.norm(M)
    residual=np.linalg.norm(C@M)/denom if denom else 0
    if eps:M=np.column_stack([M,eps*eye])
    if W is None: W=eye
    A=np.linalg.cholesky(W).T
    U,f,V=np.linalg.svd(A@M,full_matrices=False)
    ranks=[sum(f>f[0]*tol) for tol in [1e-8,1e-10,1e-12]]
    assert len(set(ranks))==1
    r=ranks[1]
    if r!=2:return f[:r]
    P=mat(k)@Z@np.linalg.solve(A,U[:,:r])
    q=np.linalg.qr(P)[0]
    tt,shear,R=geometry(k)
    overlap=np.linalg.norm(q.conj().T@tt)**2/2
    # Static response to modulation of scalar spatial gradient along x.
    s=voig(np.outer(I[0],I[0]))
    chi=np.linalg.norm(P.conj().T@s)**2
    return np.array([*f[:r],residual,1-overlap,plane(q,R),plane(shear,R),chi])
def poly(d):
    # Homogeneous coefficients in stress matrix. Enforce H(k) k=0 and tr(H)=0.
    def exps(r):
        return [i for i in product(range(r+1),repeat=3) if sum(i)==r]
    a=exps(d); b=exps(d+1)
    D=np.zeros((len(a)+3*len(b),len(a),6))
    for j,p in enumerate(a):
        D[j,j]=np.trace(T,axis1=1,axis2=2)
        for l in range(3):
            i=b.index(tuple(np.array(p)+I[l]))
            D[len(a)+3*i:len(a)+3*i+3,j]=T[:,:,l].T
    D=D.reshape(len(D),-1)
    _,s,V=np.linalg.svd(D,full_matrices=True)
    for X in (D[len(a):],D):
        ranks=[np.linalg.matrix_rank(X,tol=z) for z in [1e-8,1e-10,1e-12]]
        assert len(set(ranks))==1
        print(X.shape[1]-ranks[0],end=' ')
    null=V[np.sum(s>1e-10):].reshape(-1,len(a),6)
    n=np.array([1,2,3])/np.sqrt(14)
    Q=np.einsum('ijk,j->ik',null,np.prod(n**a,axis=1))
    print('generic TT span',sum(np.linalg.svd(Q,compute_uv=False)>1e-10))
def run():
    print('det S',np.linalg.det(S))
    print('poly d, solenoidal and TT nullity')
    for d in range(5):
        print(d,end=' ')
        poly(d)
    rng=np.random.default_rng(455)
    ns=rng.normal(size=(100,3))
    ns/=np.linalg.norm(ns,axis=1)[:,None]
    k=.03*ns[0]
    for rows in [(),(0,),(1,2,3)]:
        print('constraint rows',rows,'frequencies',analyse(k,rows=rows))
    W=np.diag([1,1,1,1.25,1.25,1.25])
    for name,opts in [('bond',{}),('frame',dict(L=S)),('cubic',dict(L=S,W=W)),('moves',dict(L=S,F=rng.uniform(.8,1.2,6)))]:
        print(name,'k, min/mean/max w/k³, max ratio, max Ward err, max TT loss, rot and shear trace /2, mean chi')
        last=None
        for h in [.96,.48,.24,.12,.06,.03,.015]:
            z=np.array([analyse(n*h,**opts) for n in ns])
            v=z[:,:2]/h**3
            assert z[:,2].max()<1e-10
            if h<=.03:assert z[:,3].max()<.0001
            print(h,*('%.8g'%x for x in [v.min(),v.mean(),v.max(),np.max(v[:,0]/v[:,1]),*z[:,2:4].max(axis=0),*z[:,4:].mean(axis=0)]))
            if last is not None and h==.015:print('final log-slope',np.log2(last/z[:,:2].mean()))
            last=z[:,:2].mean()
    for h in [.3,.03,.003]:
        print('defect eps=.001',h,analyse(h*ns[0],L=S,eps=.001))
    for N in [8,16,32]:
        K=np.indices((N,)*3).reshape(3,-1).T*(2*np.pi/N)
        C=np.array([symbol(k) for k in K])
        r=np.linalg.matrix_rank(C,tol=1.e-10)
        print('grid',N,'constraint rank',np.unique(r,return_counts=True),'sample rank loss',K[r<4][:5]/np.pi)
if __name__=='__main__':run()
