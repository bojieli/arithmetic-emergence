import numpy as np, scipy.sparse as sp
from functools import lru_cache
from scipy.interpolate import CubicSpline
x,y=np.indices((5,5))
idx=np.arange(25); inv=(5*((-x)%5)+(-y)%5).ravel()
sub=idx[idx<=inv]; lookup=np.searchsorted(sub,np.minimum(idx,inv))
n=len(sub)
weights=np.bincount(lookup)
@lru_cache(None)
def M(j):
    D=4*np.eye(n,dtype=complex)
    for k,p in enumerate(sub):
        a,b=divmod(p,5)
        for s in [-1,1]:
            D[k,lookup[5*((a+s)%5)+b]]-=1
            D[k,lookup[5*a+(b+s)%5]]-=np.exp(4j*np.pi*j*a*s/5)
    return D/8
def seed(w,h,R,pure):
    d=np.load(f'../r466/fine_{w}_1.npz')
    r=np.arange(h/2,R,h)
    X=CubicSpline(d['r'],d['X'],axis=0)(r.clip(max=d['r'][-1]))
    Y=X[:,:,0].mean(1)
    Y=1+(Y-1)*np.minimum(1,d['r'][-1]/r)
    u=X[:,:,1]
    c=np.array([.69177581,.02803415-.46928567j,.19001402-.06002362j,.19001402-.06002362j,.02803415-.46928567j])
    if pure:c=np.eye(5)[0]
    a=sum(c[j]*u[:,(x+3*j)%5]*np.exp(2j*np.pi*y*j/5) for j in range(5))/np.sqrt(2)
    a=a.reshape(len(r),25)[:,sub]
    a*=np.exp(-1j*np.angle(a[0,0]))
    return r,np.stack([np.tile(Y[:,None],(1,n)),a.real,a.imag],axis=1)
def unpack(X):
    N=X.shape[1]//2
    a={0:X[:,0]}
    for j in range(1,N+1):
        a[j]=X[:,2*j-1]+1j*X[:,2*j];a[-j]=a[j].conj()
    return a
def kernel(X,jac=False):
    a=unpack(X);N=len(a)//2
    B={k:sum(a[t]*a[k-t] for t in a if k-t in a)@M(k).T/2 for k in range(-2*N,2*N+1)}
    F={i:sum(a[t]*B[i-t] for t in a if i-t in B) for i in range(3*N+1)}
    f=np.stack([F[0].real]+[p for i in range(1,N+1) for p in [F[i].real,F[i].imag]],axis=1)
    if not jac:return f,F
    H=np.zeros((len(X),2*N+1,n,2*N+1,n))
    for i in range(N+1):
        for j in a:
            D=B[i-j][:,:,None]*np.eye(n)
            for t in a:
                if i-j-t in a:D+=a[i-j-t][:,:,None]*M(j+t)*a[t][:,None,:]
            for col,U in ([(0,1)] if j==0 else [(2*abs(j)-1,1),(2*abs(j),1j*np.sign(j))]):
                A=D*U
                H[:,max(0,2*i-1),:,col,:]+=A.real
                if i:H[:,2*i,:,col,:]+=A.imag
    return f,F,H.reshape(len(X),n*(2*N+1),-1)
def lap(r,w,h,N,Y):
    L=len(r);d=(2*N+1)*n
    T=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
    T[0,0]+=1/h**2
    F=np.repeat([0]+[j for j in range(1,N+1) for _ in range(2)],n)
    H=sp.kron(T,sp.eye(d))-sp.diags(np.tile((F*w)**2,L))
    z=np.eye(d)
    for j in range(1,N+1):
        W=np.sqrt(weights)
        mu,V=np.linalg.eigh(M(j)*W[:,None]/W)
        k=np.sqrt((j*w)**2-mu*Y**2+0j)
        if np.any((k.real>0)&((j*w)**2<mu)):raise ValueError('increase R')
        D=((V*np.exp(2j*np.arcsin(h*k/2)))@V.conj().T)*W/W[:,None]
        z[(2*j-1)*n:(2*j+1)*n,(2*j-1)*n:(2*j+1)*n]=np.block([[D.real,-D.imag],[D.imag,D.real]])
    return (H-sp.block_diag((sp.csr_matrix((L*d-d,L*d-d)),z/h**2))).tocsc()
def solve(X,r,w,h,N):
    L=len(r);d=n*(2*N+1);G=lap(r,w,h,N,X[-1,0].mean())
    pin=round(5/h)*d+2*n
    rr=np.repeat(r,d)
    # Fix phase using a compact local penalty on omitted quadrature
    Jg=sp.csc_matrix(([1.],([pin],[pin])),shape=G.shape)
    G=G+Jg
    def eq(X,full=False):
        f,F,*A=kernel(X,full)
        y=X.copy();y[:,0]-=1
        rem=G@(y.ravel()*rr)/rr+f.ravel()
        if full:
            H=sp.bsr_matrix((A[0],np.arange(L),np.arange(L+1)),shape=G.shape)
            return rem,(G+H).tocsc()
        return rem
    for it in range(25):
        R,J=eq(X,True)
        err=np.max(abs(R))
        print(w,N,it,err,np.max(abs(X[:,1])),flush=True)
        if err<1e-11:break
        dX=(sp.linalg.spsolve(J,-R*rr,permc_spec='NATURAL')/rr).reshape(X.shape)
        for s in 2.**(-np.arange(12)):
            if abs(eq(X+s*dX)).max()<err:X=X+s*dX;break
        else:break
    if err>1e-9 or np.max(abs(X[:,1]))<1e-3:return None
    print('pin',X.ravel()[pin],flush=True)
    return X
def export(X,r,w,tag):
    A=unpack(X)
    rr=np.arange(4002)*.25
    Q=np.zeros((len(rr),25,5));P=Q.copy()
    for j in range(len(A)//2+1):
        ax=A[j][:,lookup]
        a=CubicSpline(np.r_[-r[0],r],np.concatenate([ax[:1],ax]))(rr.clip(max=r[-1]))
        if j==0:Q+=((a-1)*np.minimum(1,r[-1]/np.maximum(1,rr))[:,None])[:,:,None];continue
        v=a[:,:,None]*np.exp(4j*np.pi*j*np.arange(5)/5)
        if j>=2:v*=np.cos(.5*np.pi*np.clip((rr-200)/80,0,1))[:,None,None]**2
        Q+=2*v.real;P+=2*j*w*v.imag
    np.savez_compressed(tag+'.npz',X=1+Q.reshape(-1,5,5,5),P=P.reshape(-1,5,5,5),r=rr,w=w)
if __name__=='__main__':
    import sys
    w,h,R=map(float,sys.argv[1:4]);Nmax=int(sys.argv[4]);pure=int(sys.argv[5])
    r,X=seed(w,h,R,pure)
    for N in range(2,Nmax+1):
        X=solve(np.pad(X,((0,0),(0,2),(0,0))),r,w,h,N)
        if X is None:break
        tag=f'm{w}_{h}_{R}_{N}_{pure}'
        np.savez_compressed('raw'+tag+'.npz',r=r,A=X,w=w)
        export(X,r,w,tag)
