# y-dependent (cell-transverse) linear stability of rotating lumps in d dimensions.
# 25-component block per radial node as in round406/lift/hess.py + eigen.py; radial operator from radial.Grid (l=0).
# usage: python3 transverse.py d R h J0 W0 w1,w2,...
import sys,os
os.environ.setdefault('OMP_NUM_THREADS','12')
from radial import *
import scipy.linalg as la
I25=np.eye(25);xx,zz=np.indices((5,5)).reshape(2,-1)
U25=I25[5*((xx+1)%5)+zz];W25=I25[5*xx+(xx+zz)%5]
def lap(j):
    A=W25*np.exp(2j*np.pi*j/5);return (4*I25-U25-U25.T-A-A.conj().T)/8
L0=lap(0).real
dz=np.subtract.outer(np.arange(5),np.arange(5))
T25=np.kron(np.eye(5),np.eye(5)-.8*np.cos(2*np.pi*dz/5))
Q25=np.kron(np.eye(5),(np.cos(2*np.pi*dz/5)+4*np.cos(4*np.pi*dz/5))/10)
J25=np.kron(np.eye(5),(np.sin(2*np.pi*dz/5)+2*np.sin(4*np.pi*dz/5))/5)
assert np.allclose(J25@J25,-Q25)
def hessj(X,j,om):
    Mj=lap(j);Bm=X[:,:,None]*X[:,None,:]*Mj+.5*((X**2)@L0)[:,:,None]*I25
    return (Bm+T25@Bm@T25)*.5-om**2*Q25
def transverse(G,Y,u,w,j):
    n=G.n;X=Y[:,xx]+np.sqrt(2)*np.cos(4*np.pi*zz/5)[None]*u[:,xx]
    H=hessj(X,j,w)
    Kr=(G.Ku.toarray())/np.sqrt(G.w[:,None]*G.w[None,:])
    N=25*n;K=np.kron(Kr,I25).astype(complex)
    for i in range(n):K[25*i:25*i+25,25*i:25*i+25]+=H[i]
    A=np.zeros((2*N,2*N),complex);A[:N,N:]=np.eye(N);A[N:,:N]=-K;A[N:,N:]=-2*w*np.kron(np.eye(n),J25)
    lam=la.eigvals(A);e=la.eigvalsh(K,subset_by_index=[0,1])
    o=np.argsort(-lam.real)[:4]
    # validation residual of the phase zero mode in the j=0 block
    return lam[o],e
if __name__=='__main__':
    d=float(sys.argv[1]);R=float(sys.argv[2]);h=float(sys.argv[3]);J0=float(sys.argv[4]);W0=float(sys.argv[5])
    G=Grid(d,R,h);Y,u=guess(G,J0,W0);Y=np.clip(Y,.05,None);s=newton(G,Y,u,J=J0,maxit=400);assert s is not None
    w=s['w'];cur=s
    for tg in [float(t) for t in sys.argv[6].split(',')]:
        while abs(tg-w)>1e-12:
            dw=np.clip(tg-w,-.003,.003)
            while True:
                t=newton(G,cur['Y'],cur['u'],w=w+dw,maxit=40)
                if t is not None and np.abs(t['u']).max()>1e-6 and np.abs(t['u']-cur['u']).max()<.3*np.abs(cur['u']).max():break
                dw/=2;assert abs(dw)>1e-7
            cur=t;w+=dw
        q=summary(G,cur)
        for j in [1,2]:
            lam,e=transverse(G,cur['Y'],cur['u'],cur['w'],j)
            print('TRANS d=%g R=%g h=%g j=%d J=%.8g w=%.7f bind=%.5e rms=%.4g umax=%.4g maxRe=%.4e Im=%.4f lowest_static=%.4e %.4e'%(d,G.R,h,j,q['J'],q['w'],q['bind'],q['rms'],q['umax'],lam[0].real,abs(lam[0].imag),e[0],e[1]),flush=True)
