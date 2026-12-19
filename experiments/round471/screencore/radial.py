# Radial stationary rotating lumps of the R406 revised-rule reduced sector in d spatial dimensions.
# Cell-centred finite volumes, damped Newton at fixed charge J or fixed frequency w.
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.special import gamma
x5=np.arange(5);U5=np.roll(np.eye(5),1,axis=1)
def M(k):return (np.diag(4-2*np.cos(2*np.pi*k*x5/5))-U5-U5.T)/8
B,C,D=M(0),M(2),M(4)
ev,evec=np.linalg.eigh(C);m=np.sqrt(ev[0]);vec=evec[:,0]*np.sqrt(5)*np.sign(evec[:,0].sum())
def sphere(d):return 2*np.pi**(d/2)/gamma(d/2)
class Grid:
    def __init__(s,d,R,h,ell=0):
        s.d=d;s.h=h;n=s.n=int(round(R/h));s.R=n*h;S=s.S=sphere(d)
        s.r=(np.arange(n)+.5)*h;e=np.arange(n+1)*h
        s.w=S*(e[1:]**d-e[:-1]**d)/d
        A=S*e**(d-1) if d!=1 else S*np.ones(n+1)
        A[0]=0
        s.A=A
        def K(beta):
            main=(A[:-1]+A[1:])/h;main[-1]=A[-2]/h+beta
            return sp.diags([-A[1:-1]/h,main,-A[1:-1]/h],[-1,0,1]).tocsr()
        s.betaY=S*(d-2)*s.r[-1]**(d-2) if d>2 else 2*A[-1]/h
        s.KY=K(s.betaY);s.Ku=K(2*A[-1]/h)
def pot(Y,u):
    # Y,u arrays (n,5) real. returns V5 (n), gY, gu (n,5)
    a=(Y*Y+u*u)/2;g=Y*u;hh=u*u
    Ba=a@B;Cg=g@C;Dh=hh@D
    V=(a*Ba/2+g*Cg/2+hh*Dh/16).sum(1)
    return V,Y*Ba+u*Cg,u*Ba+Y*Cg+u*Dh/4,(Ba,Cg,Dh)
def hess(Y,u):
    # (n,10,10) Hessian of V5 in (Y,u)
    V,gY,gu,(Ba,Cg,Dh)=pot(Y,u);n=len(Y);H=np.zeros((n,10,10))
    def dg(v):
        o=np.zeros((n,5,5));o[:,x5,x5]=v;return o
    def sand(p,Mx,q):return p[:,:,None]*Mx[None]*q[:,None,:]
    H[:,:5,:5]=dg(Ba)+sand(Y,B,Y)+sand(u,C,u)
    H[:,:5,5:]=sand(Y,B,u)+dg(Cg)+sand(u,C,Y)
    H[:,5:,:5]=H[:,:5,5:].transpose(0,2,1)
    H[:,5:,5:]=dg(Ba)+sand(u,B,u)+sand(Y,C,Y)+dg(Dh)/4+sand(u,D,u)/2
    return H
def hess_v(Y,u):
    # (n,5,5) Hessian in the imaginary (phase) direction of psi
    V,gY,gu,(Ba,Cg,Dh)=pot(Y,u);n=len(Y);o=np.zeros((n,5,5))
    o[:,x5,x5]=Ba-Dh/4
    return o+Y[:,:,None]*C[None]*Y[:,None,:]+u[:,:,None]*D[None]*u[:,None,:]/2
def energy(G,Y,u,J=None,w=None):
    V,gY,gu,_=pot(Y,u);y=Y-1
    Eg=.5*(np.sum(y*(G.KY@y))+np.sum(u*(G.Ku@u)))
    S2=np.sum(G.w[:,None]*u*u)
    if J is not None: w=5*J/S2
    E5=Eg+np.sum(G.w*V)+.5*w*w*S2
    gradY=G.KY@y+G.w[:,None]*gY
    gradu=G.Ku@u+G.w[:,None]*(gu-w*w*u)
    return E5/5,w,w*S2/5,gradY,gradu
def blockdiag(Hb):
    n,k,_=Hb.shape
    return sp.bsr_matrix((Hb,np.arange(n),np.arange(n+1)),shape=(n*k,n*k)).tocsr()
def sparse_hessian(G,Y,u,w):
    n=G.n;H=hess(Y,u)*G.w[:,None,None]
    H[:,np.arange(5,10),np.arange(5,10)]-=w*w*G.w[:,None]
    P=sp.kron(G.KY,sp.diags([1.]*5+[0.]*5))+sp.kron(G.Ku,sp.diags([0.]*5+[1.]*5))
    return (P+blockdiag(H)).tocsc()
def newton(G,Y,u,J=None,w=None,tol=1e-11,maxit=200,verbose=False):
    n=G.n;mu=0.
    E,w_,Jc,gY,gu=energy(G,Y,u,J,w)
    Wd=np.repeat(G.w,10)
    for it in range(maxit):
        g=np.hstack([gY,gu]).ravel();res=np.abs(g/Wd).max()
        if verbose:print(it,E,w_,Jc,res,mu,flush=True)
        if res<tol:break
        Hs=sparse_hessian(G,Y,u,w_)
        ok=False
        for _ in range(40):
            lu=splu((Hs+mu*sp.diags(Wd)).tocsc())
            dz=lu.solve(-g)
            if J is not None:
                v=np.hstack([np.zeros((n,5)),G.w[:,None]*u]).ravel();S2=np.sum(G.w[:,None]*u*u);c=4*w_*w_/S2
                q=lu.solve(v);dz=dz-c*(v@dz)/(1+c*(v@q))*q
            dz=dz.reshape(n,10)
            Yn=Y+dz[:,:5];un=u+dz[:,5:]
            En,wn,Jn,gYn,gun=energy(G,Yn,un,J,w)
            resn=np.abs(np.hstack([gYn,gun]).ravel()/Wd).max()
            good=np.isfinite(En) and ((En<E+1e-13*abs(E) and resn<10*res) if J is not None else resn<res)
            if good or (res<1e-6 and resn<res):
                ok=True;break
            mu=max(4*mu,1e-4)
        if not ok:return None
        Y,u,E,w_,Jc,gY,gu=Yn,un,En,wn,Jn,gYn,gun;mu*=.25
        if mu<1e-9:mu=0.
    else:
        return None
    return dict(Y=Y,u=u,E=E,w=w_,J=Jc,res=res,it=it)
def summary(G,s):
    Y,u=s['Y'],s['u'];S2=np.sum(G.w[:,None]*u*u)
    rms=np.sqrt(np.sum(G.w[:,None]*u*u*G.r[:,None]**2)/S2)
    E=s['E']
    if G.d>2:E=E+0  # exterior tail energy is already in KY boundary term
    return dict(d=G.d,R=G.R,h=G.h,J=s['J'],w=s['w'],E=E,bind=1-E/(m*s['J']),rms=rms,umax=np.abs(u).max(),Y0=Y[0].mean(),YR=Y[-1].mean(),res=s['res'])
def guess(G,J,W):
    u=np.exp(-G.r[:,None]**2/(2*W*W))*vec[None]
    S2=np.sum(G.w[:,None]*u*u);u*=np.sqrt(5*J/(m*S2))
    rhs=-(G.w[:,None]*(u*(u@C)))
    y=splu(G.KY.tocsc()).solve(rhs)
    return 1+y,u
def fmt(q):return ' '.join('%s=%.9g'%(k,v) for k,v in q.items())
