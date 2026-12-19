from cell import *
from scipy.linalg import eigh
def project(p,k,h,two):
    # scalar lowest eigenpair per label. Fixed period n and transverse Bloch quasi-momentum
    n,N=p.shape
    D=[np.exp(1j*h*kx)*np.roll(np.eye(n),-1,axis=0)-np.eye(n) for kx in k]
    A=b[p]
    U=np.zeros((N,n),complex);lam=np.zeros(N)
    for i,a in enumerate(A.T):
        z=sum(d.conj().T@(np.roll(a,-j)[:,None]*d) for j,d in enumerate(D))
        e,x=eigh(z,subset_by_index=[0,0],check_finite=False)
        lam[i]=e[0]/h**2
        U[i]=x[:,0]*np.exp(-1j*np.angle(x[:,0].sum()))
    overlap=U.conj()@U.T
    K=M*overlap+np.diag(lam)
    projected=np.linalg.eigvalsh(K)
    residual2=(M@M)*overlap-(M*overlap)@(M*overlap)
    norm2=max(0,np.linalg.eigvalsh(residual2)[-1])
    lo=b.min()*sum((2*np.sin(np.pi/n-h*abs(kx)/2)/h)**2 for kx in k)
    assert max(abs(k))*h<np.pi/n and lo>projected[-1]
    radius=norm2/(lo-projected[-1])
    bh=directional(cell(p),*k) if two else k[0]**2/(1/A).mean(axis=0)
    exactlim=np.linalg.eigvalsh(M+np.diag(bh))
    best=np.linalg.eigvalsh(M)+bh.mean()
    ev=projected-exactlim
    dist=lambda x:np.max(abs(projected-x))
    print('%.5f %.7g %.9g %.9g %.9g %.9g %.9g %.9g'%(n*h,lo,norm2,radius,max(abs(ev)),dist(best),np.ptp(lam),max(abs(lam-bh))),flush=True)
    return projected,radius
def direct(p,k,h):
    n=len(p)
    d=np.kron(np.exp(1j*h*k[0])*np.roll(np.eye(n),-1,axis=0)-np.eye(n),np.eye(N))
    K=np.kron(np.eye(n),M)+d.conj().T@(b[p].ravel()[:,None]*d)/h**2
    return eigh(K,eigvals_only=True,subset_by_index=[0,124])
if __name__=='__main__':
 print('period lowerGapFloor residual2 radius targetErr commonTraceErr rawSpread rawTargetErr')
 for key,p,k in [('X',indices(seq('X'*5)[0]),np.array([.8])),('tour',H,np.array([.8])),('oblique',H,np.array([.8,.8])/np.sqrt(2)),('side',H,np.array([.8,0]))]:
    print(key)
    for period in [1.,.5,.25,.125,.0625]:
        h=period/len(p)
        proj,radius=project(p,k,h,len(k)>1)
        if key=='X':
            exact=direct(p,k,h)
            print(' full-projection range',min(exact-proj),max(exact-proj),flush=True)
            assert np.all(exact-proj<=1e-9) and np.all(exact-proj>=-radius-1e-9)
