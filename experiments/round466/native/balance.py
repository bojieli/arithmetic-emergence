import numpy as np, scipy.sparse as sp
from radial import Grid,newton,m,M,blockdiag

# Each real amplitude multiplies sqrt(2)cos(jθ) or -sqrt(2)sin(jθ), except DC.
def coeff(N):
    U=np.zeros((2*N+1,2*N),complex);U[0,0]=1
    for j in range(1,N+1):
        U[j,2*j-2 if j>1 else 1]=1/np.sqrt(2)
        if j>1:U[j,2*j-1]=1j/np.sqrt(2)
        U[-j]=U[j].conj()
    return U
def kernel(X,N,jac=False):
    U=coeff(N)
    x={j:X@U[j] for j in range(-N,N+1)}
    B={k:sum(x[j]*x[k-j] for j in x if k-j in x)@M(2*k)/2 for k in range(-2*N,2*N+1)}
    F={i:sum(x[t]*B[i-t] for t in x if i-t in B) for i in range(3*N+1)}
    f=np.stack([F[0].real,F[1].real*np.sqrt(2)]+[g*np.sqrt(2) for i in range(2,N+1) for g in [F[i].real,F[i].imag]],axis=2)
    if not jac:return f,F
    # H[i,j] = sum X_i-t M_t X_t-j + δ B_i-j
    H=np.zeros((len(X),2*N,5,2*N,5))
    for i in range(N+1):
        for j in x:
            D=np.zeros((len(X),5,5),complex)
            D[:,range(5),range(5)]=B[i-j]
            for t in x:
                if i-j-t in x:D+=x[i-j-t][:,:,None]*M(2*(j+t))*x[t][:,None,:]
            for a in np.flatnonzero(U[i]):
                for b in np.flatnonzero(U[j]):
                    H[:,a,:,b,:]+=((1 if i==0 else 2)*U[i,a].conj()*U[j,b]*D).real
    return f,F,H.reshape(len(X),10*N,10*N)
def operator(r,h,w,N,YR):
    L=len(r); d=N*10
    freq=np.repeat([0,1]+[j for j in range(2,N+1) for _ in range(2)],5)*w
    T=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
    T[0,0]+=1/h**2
    H=sp.kron(T,sp.eye(d))-sp.diags(np.tile(freq**2,L))
    z=np.zeros((d,d))
    z[:5,:5]=np.eye(5)
    z[5:10,5:10]=-np.eye(5)
    for j in range(2,N+1):
        mu,W=np.linalg.eigh(M(2*j))
        k=np.sqrt((j*w)**2-mu*YR**2+0j)
        D=(W*np.exp(2j*np.arcsin(h*k/2)))@W.T
        z[(j-1)*10:j*10,(j-1)*10:j*10]=np.block([[D.real,-D.imag],[D.imag,D.real]])
    return (H-sp.block_diag((sp.csr_matrix((L*d-d,L*d-d)),z/h**2))).tocsc()
def flatten(y):return y.swapaxes(1,2).ravel()
def solve(r,h,w,N,X):
    L=len(r); H=operator(r,h,w,N,X[-1,:,0].mean())
    def eq(X,full=False):
        f,F,*A=kernel(X,N,full)
        y=X.copy();y[:,:,0]-=1
        a=np.repeat(r,10*N)
        residual=H@flatten(y*r[:,None,None])/a+flatten(f)
        if full:return residual,H+blockdiag(A[0])
        return residual
    init=X.copy()
    for it in range(30):
        R,J=eq(X,True)
        err=abs(R).max()
        if err<1e-11:break
        a=np.repeat(r,10*N)
        dx=(sp.linalg.spsolve(J.tocsc(),-R*a)/a).reshape(L,2*N,5).swapaxes(1,2)
        for lam in 2.**(-np.arange(11)):
            new=X+dx*lam
            if abs(eq(new)).max()<err:
                X=new
                break
        else:break
    def stats(X):
        f,F=kernel(X,N)
        total=eq(X).reshape(L,2*N,5)
        norm=lambda v: np.sqrt(h*np.sum(abs(v*r[:,None])**2)*4*np.pi/5)
        low=np.linalg.norm([norm(total[:,i]) for i in range(2*N)])
        high=np.sqrt(2)*np.linalg.norm([norm(F[i]) for i in range(N+1,3*N+1)])
        imag=np.sqrt(2)*norm(F[1].imag)
        return low,imag,high,np.linalg.norm([low,imag,high])
    if err>1e-10 or np.max(abs(X[:,:,1]))<.001:
        print('failed',w,N,it,err,flush=True)
        return None
    print('sol',w,N,it,err,*stats(init),*stats(X),np.max(abs(X[:,:,1])),np.max(abs(X[:,:,2])),flush=True)
    return X
def start(h,R,ws,nmax,tag):
    G=Grid(3,R,h);r=G.r
    d=np.load('sol1.0.npz')
    Y,u=[np.array([np.interp(G.r,d['r'],a) for a in d[key]]).T for key in ['Y','u']]
    prev=d['w']
    for w in ws:
        scale=np.sqrt((m-w)/(m-prev))
        Y,u=[np.array([np.interp(G.r*scale,G.r,a) for a in arr.T]).T for arr in (Y,u)]
        Y,u=1+(Y-1)*scale**2,u*scale**2
        state=newton(G,Y,u,w=w,tol=2e-11)
        assert state is not None and abs(state['u']).max()>1e-5
        Y,u,prev=state['Y'],state['u'],w
        X=np.stack([Y,u],axis=2)
        np.savez_compressed(f'{tag}_{w}_1.npz',X=X,r=r,w=w)
        for N in range(2,nmax+1):
            X=solve(r,h,w,N,np.pad(X,((0,0),(0,0),(0,2))))
            if X is None:break
            np.savez_compressed(f'{tag}_{w}_{N}.npz',X=X,r=r,w=w)
if __name__=='__main__':
    import sys
    start(float(sys.argv[1]),float(sys.argv[2]),[.394591845,.407,.4089,.412,.414],int(sys.argv[3]),sys.argv[4])
