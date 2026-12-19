import os
import balance as q,screen as s
import numpy as np,sys
from functools import lru_cache
from scipy.sparse.linalg import spsolve
@lru_cache(None)
def basis(N,L):
    th=np.arange(5*L)*2*np.pi/(5*L)
    U=q.coeff(N)
    A=(np.exp(1j*th[:,None]*np.arange(-N,N+1))@U[np.arange(-N,N+1)]).real.reshape(5,L,2*N)
    G=np.einsum('ila,ilb->lab',A,A)/5
    phi=np.exp(-1j*th[:,None]*np.arange(3*N+1))/(5*L)
    proj=np.einsum('zla,zlb->lab',A,A)/5
    return A,G,phi
def fitkernel(X,N,jac=False):
    if alpha==1:
        f,F,*a=q.kernel(X,N,jac)
    else:
        T=np.array([1]+[1 if j%5 not in [2,3] else -1 for j in [1]+[k for k in range(2,N+1) for _ in (0,1)]])
        f,F,*a=q.kernel(X,N,jac);g,K,*b=q.kernel(X*T,N,jac)
        d=(1-alpha)/2
        f=(1-d)*f+d*T*g
        for j in F:F[j]=(1-d)*F[j]+d*(-1 if j%5 in (2,3) else 1)*K[j]
        if jac:a[0]=(1-d)*a[0]+d*b[0]*T.repeat(5)[None,None,:]*T.repeat(5)[None,:,None]
    if not mu:return f,F,*a
    A,G,phi=basis(N,nq)
    x=X@A.reshape(-1,2*N).T
    rho=(x*x).reshape(len(X),5,5,nq).mean((1,2))
    if mode=='cw':
        g=mu**2*.5*rho*np.log(rho);H=mu**2*(np.log(rho)+1)
    else:
        g=mu**2*(1-rho**(-.5));H=mu**2*rho**(-1.5)
    D=x*np.tile(g,5)[:,None,:]
    f+=D@A.reshape(-1,2*N)/(nq*5)
    extra=D@phi
    for i in F:F[i]+=extra[:,:,i]
    if jac:
        Z=np.einsum('rxb,lab->rlax',X,G,optimize=True).reshape(len(X),nq,N*10)
        a[0]+=(Z.swapaxes(1,2)*H[:,None,:])@Z/(5*nq)
        a[0].reshape(len(X),2*N,5,2*N,5)[:]+=np.einsum('rl,lab,ij->raibj',g,G,np.eye(5),optimize=True)/nq
    return f,F,*a
def solve(X,w,r,h):
    N=X.shape[-1]//2
    H=q.operator(r,h,w,N,1)
    end=(len(r)-1)*10*N
    H=H.tolil()
    H[end:end+5,end:end+5]+=np.eye(5)*((1-np.exp(-2*np.arcsinh(mu*h/2)))/h**2)
    H=H.tocsc()
    a=np.repeat(r,10*N)
    def eq(X,j=False):
        f,F,*A=fitkernel(X,N,j)
        y=X.copy();y[:,:,0]-=1
        R=H@q.flatten(y*r[:,None,None])/a+q.flatten(f)
        return R,F,H+q.blockdiag(A[0]) if j else None
    def stats(X,R,F):
        norm=lambda y:np.sqrt(h*np.sum(abs(y*r[:,None])**2)*4*np.pi/5)
        hi=np.sqrt(2)*np.linalg.norm([norm(F[j]) for j in range(N+1,3*N+1)])
        im=np.sqrt(2)*norm(F[1].imag)
        power=0
        for j in range(2,N+1):
            lam,V=np.linalg.eigh(q.M(2*j));k=np.sqrt(np.maximum(0,(w*j)**2-lam))
            b=(X[-1,:,2*j-2]+1j*X[-1,:,2*j-1])@V
            power+=4*np.pi*r[-1]**2/5*w*j*np.sum(abs(b)**2*k*np.sqrt(1-(k*h/2)**2))
        return im,hi,power
    for it in range(18):
        R,F,J=eq(X,True)
        err=abs(R).max()
        if it==0:
            start=stats(X,R,F)
        if err<1e-10 and abs(X[:,:,1]).max()>.002:
            print('ok',alpha,mu,w,N,it,err,*start,*stats(X,R,F),abs(X[:,:,1]).max(),flush=True)
            return X
        dx=(spsolve(J.tocsc(),-R*a)/a).reshape(len(r),2*N,5).swapaxes(1,2)
        for k in range(9):
            Z=X+dx*2**(-k)
            if abs(eq(Z)[0]).max()<err:X=Z;break
        else:break
    print('fail',alpha,mu,w,N,it,err,abs(X[:,:,1]).max(),flush=True)
def seed(w,h,R,mode,f):
    G=s.b.Grid(3,R,h);s.configure(G,s.MU*f,mode)
    z=np.load(os.environ.get('R445','../r445')+'/'+mode+'-1.0-200.0-0.25.npz')
    def interpolate(x,tail):
        return np.array([np.interp(G.r,z['r'],a,right=tail) for a in z[x].T]).T
    t=dict(Y=interpolate('Y',1),u=interpolate('u',0),w=float(z['w']))
    for a in np.linspace(1,f,21) if f!=1 else [f]:
        s.configure(G,s.MU*a,mode)
        t=s.b.newton(G,t['Y'],t['u'],w=t['w'])
    while abs(t['w']-w)>1e-9:t=s.b.newton(G,t['Y'],t['u'],w=t['w']+np.clip(w-t['w'],-.002,.002))
    return np.stack([t['Y'],t['u']],axis=2),G.r
alpha=1.;mu=0.;nq=8;mode='mass'
if __name__=='__main__':
    mode=sys.argv[1];w,h,R,f=map(float,sys.argv[2:6]);N=int(sys.argv[6]);tag=sys.argv[7]
    mu=s.MU*f
    X,r=seed(w,h,R,mode,f)
    np.savez_compressed(tag+'_1.npz',X=X,r=r,w=w)
    X=np.pad(X,((0,0),(0,0),(0,2*N-2)))
    alpha=0.
    X=solve(X,w,r,h)
    step=.25
    a=0.
    while a<1 and step>.001:
        alpha=min(1,a+step)
        Z=solve(X,w,r,h)
        if Z is None:step/=2;continue
        X=Z;a=alpha
        np.savez_compressed(tag+'_last.npz',X=X,r=r,w=w,alpha=a)
    if a==1:
        np.savez_compressed(tag+'_'+str(N)+'.npz',X=X,r=r,w=w)
