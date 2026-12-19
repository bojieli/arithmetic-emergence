import numpy as np
from scipy.sparse import diags,kron,eye,bsr_matrix
from scipy.sparse.linalg import spsolve
from scipy.optimize import brentq
import sys
from pathlib import Path
root=Path('../../round466/native') if Path('../../round466/native').exists() else Path('.')
def M(j,q):
    U=np.roll(np.eye(5),1,axis=1)
    return (np.diag(4-2*np.cos(2*np.pi*(2*j*np.arange(5)+q)/5))-U-U.T)/8
def load(w,h,R,N,rev):
    n=1 if rev else 4
    data=np.load(root/('%s_%s_%s.npz'%('fine' if w>=.394 else 'strong',w,n)))
    rr,X=data['r'],data['X']
    assert abs(data['w']-w)<1e-8
    r=(np.arange(round(R/h))+.5)*h
    assert r[-1]<=rr[-1]
    # Cubic splines and even origin
    from scipy.interpolate import CubicSpline
    X=CubicSpline(np.r_[-rr[::-1],rr],np.concatenate([X[::-1],X]))(r)
    x={0:X[:,:,0],1:X[:,:,1]/np.sqrt(2)}
    for m in range(2,n+1):x[m]=(X[:,:,2*m-2]+1j*X[:,:,2*m-1])/np.sqrt(2)
    x.update({-k:v.conj() for k,v in x.items() if k})
    return r,x
def system(w,h,R,N,q,rev=False):
    r,x=load(w,h,R,N,rev)
    L=len(r)
    modes=np.arange(-N,N+1)
    d=len(modes)*5
    H=np.zeros((L,d,d),complex)
    F=np.repeat(modes*w,5)
    for i,a in enumerate(modes):
        for j,b in enumerate(modes):
            if rev and ((2*a+2)%5-2)!=((2*b+2)%5-2) and ((2*a+2)%5-2)-((2*b+2)%5-2)!=2*(a-b):continue
            z=H[:,5*i:5*i+5,5*j:5*j+5]
            for m,xm in x.items():
                if a-b-m not in x:continue
                xn=x[a-b-m]
                z[:,range(5),range(5)]+=.5*(xm*xn)@M(a-b,0)
                z[:]+=xm[:,:,None]*M(b+m,q)*xn[:,None,:]
    # Local -d²/dr² acting on r times field. Odd ghost at 0. At R outgoing in open sectors.
    for i,m in enumerate(modes):
        eig,V=np.linalg.eigh(M(m,q))
        k=np.sqrt((m*w)**2-eig*x[0][-1].mean()**2+0j)
        outgoing=(V*np.exp(2j*np.arcsin(k*h/2)))@V.T
        if m<0:outgoing=outgoing.conj()
        H[-1,5*i:5*i+5,5*i:5*i+5]-=outgoing/h**2
    K=diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
    K[0,0]+=1/h**2
    A=bsr_matrix((H,np.arange(L),np.arange(L+1)),shape=(L*d,L*d))+kron(K,eye(d),format='csr')-diags(np.tile(F**2,L))
    U=np.zeros((L,d,2))
    for i,m in enumerate([-1,1]):
        off=5*(m+N)
        y=r[:,None]*np.roll(x[1],-pow(int(2*m),-1,5)*q,axis=1)
        U[:,off:off+5,i]=y/np.linalg.norm(y)
    U=U.reshape(-1,2)
    return A.tocsc(),U,np.tile(F,L)
def inv(A,U,F,gamma=0):
    C=A if not gamma else A+diags(gamma**2-2j*F*gamma)
    Y=spsolve(C,U,permc_spec='NATURAL')
    D=np.linalg.inv(U.T@Y)
    return D,Y@D
def diagnose(w,h,R,N,q,rev=False,solve=False):
    A,U,F=system(w,h,R,N,q,rev)
    def vals(D):return [D[0,0].real,abs(D[0,1]),D[0,0].imag,np.linalg.det(D).real]
    B=U.T@(A@U)
    D,Y=inv(A,U,F)
    Z=(Y.conj().T@(F[:,None]*Y))[1,1].real
    out=[w,h,R,N,q,rev,*vals(B),*vals(D),Z,np.sqrt(max(0,-np.linalg.det(D).real))/(2*Z)]
    if solve and np.linalg.det(D).real<0:
        fun=lambda g:np.linalg.det(inv(A,U,F,g)[0]).real
        gamma=brentq(fun,0,.004,xtol=1e-10)
        G,T=inv(A,U,F,gamma)
        v=T@np.linalg.svd(G)[-1][-1].conj()
        out.extend([gamma,np.linalg.norm(U.T@v)**2/np.linalg.norm(v)**2])
    print(' '.join(str(j) if type(j) in (int,bool) else '%.10g'%j for j in out),flush=True)
if __name__=='__main__':
    w=.394591845
    print('w h R mmax y rev bareDiag bareMix bareIm bareDet effDiag effMix effIm effDet Z growthEst [root overlap]')
    for q in [1,2]:
        for rev in [False,True]:
            for n in [1,2,3,4]:
                diagnose(w,1,160,n,q,rev,n==4)
