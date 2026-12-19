# linear stability of rotating lumps: quadratic eigenproblem in the rotating frame with Coriolis term.
# usage: python3 stab.py d R h J0 W0 w1,w2,...   (targets reached by frequency continuation from a fixed-J start)
import sys,os
os.environ.setdefault('OMP_NUM_THREADS','8')
from radial import *
import scipy.linalg as la
def stability(G,Y,u,w,ell):
    n=G.n;bar=ell*(ell+G.d-2)/G.r**2
    Hs=sparse_hessian(G,Y,u,w).toarray()
    Hv=hess_v(Y,u)*G.w[:,None,None]
    Hv[:,x5,x5]+=(-w*w)*G.w[:,None]
    Lv=(sp.kron(G.Ku,sp.eye(5))+blockdiag(Hv)).toarray()
    N=15*n;L=np.zeros((N,N));L[:10*n,:10*n]=Hs;L[10*n:,10*n:]=Lv
    wd=np.r_[np.repeat(G.w,10),np.repeat(G.w,5)];L[np.arange(N),np.arange(N)]+=wd*np.r_[np.repeat(bar,10),np.repeat(bar,5)]
    s=1/np.sqrt(wd);L=L*s[:,None]*s[None,:]
    iu=(np.arange(n)[:,None]*10+5+x5[None]).ravel();iv=10*n+np.arange(5*n)
    Gm=np.zeros((N,N));Gm[iu,iv]=2*w;Gm[iv,iu]=-2*w
    A=np.zeros((2*N,2*N));A[:N,N:]=np.eye(N);A[N:,:N]=-L;A[N:,N:]=-Gm
    lam=la.eigvals(A)
    static_neg=int((la.eigvalsh(L)<-1e-9).sum())
    o=np.argsort(-lam.real)[:6]
    return lam[o],static_neg
if __name__=='__main__':
    d=float(sys.argv[1]);R=float(sys.argv[2]);h=float(sys.argv[3]);J0=float(sys.argv[4]);W0=float(sys.argv[5])
    targets=[] if sys.argv[6]=='start' else [float(t) for t in sys.argv[6].split(',')];ells=[int(e) for e in os.environ.get('ELLS','0,1,2').split(',')]
    G=Grid(d,R,h);Y,u=guess(G,J0,W0);Y=np.clip(Y,.05,None);s=newton(G,Y,u,J=J0,maxit=400)
    assert s is not None
    w=s['w'];cur=(s['Y'],s['u'])
    def report(G,t):
        q=summary(G,t)
        for ell in ells:
            lam,neg=stability(G,t['Y'],t['u'],t['w'],ell)
            print('STAB d=%g R=%g h=%g ell=%d J=%.8g w=%.7f bind=%.5e rms=%.4g maxRe=%.3e Im=%.4f neg=%d top:'%(d,G.R,h,ell,q['J'],q['w'],q['bind'],q['rms'],lam[0].real,abs(lam[0].imag),neg),' '.join('%.2e%+.2ej'%(z.real,z.imag) for z in lam[:4]),flush=True)
    if sys.argv[6]=='start':report(G,s);sys.exit()
    for tg in targets:
        while abs(tg-w)>1e-12:
            dw=np.clip(tg-w,-.003,.003);ok=False
            while abs(dw)>1e-7:
                t=newton(G,cur[0],cur[1],w=w+dw,maxit=40)
                if t is not None and np.abs(t['u']).max()>1e-6 and np.abs(t['u']-cur[1]).max()<.3*np.abs(cur[1]).max():ok=True;break
                dw/=2
            if not ok:print('CONT FAIL d=%g at w=%g target %g'%(d,w,tg),flush=True);sys.exit()
            cur=(t['Y'],t['u']);w+=dw
        report(G,t)
