# sparse shift-invert version of transverse.py: growth rates near several shifts (finds slow real modes cheaply).
# usage: python3 transverse_sp.py d R h J0 W0 w1,w2,...
import sys,os
os.environ.setdefault('OMP_NUM_THREADS','2')
from transverse import *
from scipy.sparse.linalg import eigs,eigsh
def trans_sp(G,Y,u,w,j):
    n=G.n;X=Y[:,xx]+np.sqrt(2)*np.cos(4*np.pi*zz/5)[None]*u[:,xx]
    H=hessj(X,j,w);s=sp.diags(1/np.sqrt(G.w))
    K=(sp.kron(s@G.Ku@s,sp.eye(25))+blockdiag(H)).tocsc()
    N=25*n
    A=sp.bmat([[None,sp.eye(N)],[-K,-2*w*sp.kron(sp.eye(n),J25)]],format='csc').astype(complex)
    best=0.;bl=0
    for sig in [0.0+1e-4j,0.03,0.08,0.15,0.3]:
        try:
            l=eigs(A,sigma=sig,k=6,tol=1e-9,return_eigenvectors=False)
            if l.real.max()>best:best=l.real.max();bl=l[l.real.argmax()]
        except Exception as e:print('eigs fail',sig,repr(e)[:80])
    e=eigsh(K,k=2,sigma=-.05,tol=1e-10,return_eigenvectors=False)
    return best,bl,np.sort(e)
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
            best,bl,e=trans_sp(G,cur['Y'],cur['u'],cur['w'],j)
            print('TSP d=%g R=%g h=%g j=%d J=%.8g w=%.7f bind=%.5e rms=%.4g umax=%.4g rate=%.5e (lam=%.4e%+.4ej) lowest_static=%.4e %.4e'%(d,G.R,h,j,q['J'],q['w'],q['bind'],q['rms'],q['umax'],best,bl.real if best>0 else 0,bl.imag if best>0 else 0,e[0],e[1]),flush=True)
