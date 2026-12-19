import numpy as np
from pathlib import Path
from scipy.sparse.linalg import cg,LinearOperator
from scipy.fft import rfft,irfft
c=.712768189823743
def table(r):
 with open('../../round741/boost/0_2.bin' if r==769 else f'../../round{r}/distances/0_2.bin','rb') as f:
    L=np.fromfile(f,'i',1)[0]
    ids=np.fromfile(f,'i',625).reshape(125,5)
    np.fromfile(f,'d',250)
    b=np.fromfile(f,'d').reshape(L,125)
 return ids,b
ids,_=table(769)
M=(4*np.eye(125)-np.eye(125)[ids[:,1:]].sum(1))/8
mass,U=np.linalg.eigh(M)
def stats(R=96):
    z=np.load('../../round494/moving/weak.npz')
    A=z['A']
    r=c*.02*np.arange(len(A))
    i,j=np.indices((5,5));opp=((-i)%5*5+(-j)%5).ravel()
    s=np.arange(25)
    lookup=np.searchsorted(s[s<=opp],np.minimum(s,opp))
    t=np.clip((R-r)/16,0,1)
    weight=(r*t**3*(10+t*(-15+6*t)))**2
    W=[]
    for m in range(1,5):
        v=m*(A[:,2*m-1]+1j*A[:,2*m])
        H=v.T@(weight[:,None]*v.conj())
        p=np.exp(4j*np.pi*m*np.arange(5)/5)
        W.append(np.kron(H[lookup,:][:,lookup],np.outer(p,p.conj())).real)
    return np.array(W)/np.trace(sum(W))
W=stats();wm=W.sum(0)
project=np.diag(U.T@W[0]@U)
mu=mass[project.argmax()]
I=np.isclose(mass,mu)
V=U[:,I]
def operator(b,h,mu,V):
    # curvature for all eigenvectors at this mass
    L,N=b.shape
    if h==0:return V.T@np.diag(1/np.mean(1/b,axis=0))@V
    def G(x):return (4*x-sum(x[:,i] for i in ids[:,1:].T))/8
    def D(x):return np.roll(x,-1,0)-x
    def T(x):return np.roll(x,1,0)-x
    def op(x):
        y=x.reshape(L,N)
        return (T(b*D(y))+h*h*(G(y)-mu*y)).ravel()
    l=4*np.sin(np.pi*np.arange(1+L//2)/L)**2
    l[0]=np.inf
    def pre(x):
        y=x.reshape(L,N)
        return irfft(rfft(y,axis=0)/l[:,None],n=L,axis=0).ravel()
    f=lambda fn:LinearOperator((L*N,L*N),matvec=fn,dtype=float)
    source=np.stack([-T(b*v) for v in V.T]).reshape(V.shape[1],-1)
    X=[]
    for g in source:
        x,err=cg(f(op),g,M=f(pre),rtol=1e-10,maxiter=300)
        assert not err
        X.append(x)
    K=V.T@(b.mean(0)[:,None]*V)-source@np.array(X).T/L
    assert np.max(np.abs(K-K.T))<1e-8
    return (K+K.T)/2
def summary(r,h):
    idx,b=table(r)
    assert np.array_equal(idx,ids)
    K=operator(b,h,mu,V)
    K0=operator(b,h,0,U[:,:1])[0,0]
    w,p=np.linalg.eigh(K)
    H=V.T@W[0]@V
    wt=np.diag(p.T@H@p)/np.trace(H)
    a=wt@w;harm=1/(wt@(1/w))
    Hfull=V.T@wm@V
    u=np.trace(K@Hfull)/np.trace(Hfull)
    species=1/np.mean(1/b,axis=0)
    print('branches',np.array2string(np.sqrt(w),max_line_width=200),np.array2string(wt,max_line_width=200))
    print('layout h neutral speciesW speciesAll coherent separate all dispersionRMS',r,h,np.sqrt(K0),np.sqrt(species@np.diag(W[0])/np.trace(W[0])),np.sqrt(species@np.diag(wm)),np.sqrt(a),np.sqrt(harm),np.sqrt(u),np.sqrt(wt@(np.sqrt(w)-np.sqrt(a))**2),flush=True)
    return [r,h,K0,a,harm,u]
if __name__=='__main__':
 print('fundamental mu',mu,'weight',project[I].sum(),'ranks',np.linalg.eigvalsh(V.T@W[0]@V))
 print('harmonic totals',np.trace(W,axis1=1,axis2=2))
 for m in np.unique(np.round(mass,9)):
    e=U[:,np.isclose(mass,m)]
    print('mass',m,'sqrt',np.sqrt(m),'fraction',np.trace(e.T@wm@e))
 rows=[summary(r,h) for r in [769,770,771]for h in [0,.02,.04]]
 np.savetxt('coefficients.txt',rows,header='round h neutral_K coherent_K separate_K all_in_mass_K')
