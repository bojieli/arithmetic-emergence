from basic import *
import scipy.optimize as so
def mono(H,T,q,cs,store=False):
    # Three symplectic leapfrog factors, composition order four
    d=cs.shape[1]
    n=(len(H)-1)//3
    Y=np.tile(np.eye(2*d),(len(cs),1,1))
    X=Y[:,:d];V=Y[:,d:]
    A=1/(2-2**(1/3))
    W=[A,1-2*A,A]
    add=cs[:,:,None]*np.eye(d)*q[:,None,None]
    Yt=[]
    for i,k in enumerate(W*n):
        if store and not i%3:Yt.append(Y.copy())
        dt=k*T/n
        V-=.5*dt*((H[i]+add)@X)
        X+=dt*V
        V-=.5*dt*((H[i+1]+add)@X)
    return (Y,np.array(Yt)) if store else Y
def grid(n,T):
 a=1/(2-2**(1/3))
 u=np.r_[0,np.cumsum([a,1-2*a,a]*n)]/n%1
 return np.where(u>.5,1-u,u)*T
def eig(Y,P,mu,T):
 d=P.shape[1]
 w=np.sqrt(mu+np.diag(P.T@M@P))
 lam,U=np.linalg.eig(Y)
 D=U[:,:d]+1j*U[:,d:]/w[None,:,None]
 # e^(-i w t) => v=-i w x
 ix=np.array([so.linear_sum_assignment(-np.abs(Di)**2)[1] for Di in D])
 matched=np.take_along_axis(lam,ix,axis=1)
 omega=w-np.angle(matched*np.exp(1j*w*T))/T
 return omega,abs(np.log(abs(lam))).max(axis=1)/T,ix,U
def slopes(pump,amp,mu,P,n=240,eps=1.e-5):
 T,f=orbit(pump,amp)
 H=hess(f(grid(n,T)) if amp>0 else np.ones((3*n+1,5)),mu,P)
 d=P.shape[1]
 R=np.r_[np.zeros((1,d)),np.eye(d),-np.eye(d)]
 Y,Yt=mono(H,T,np.full(len(R),eps),R,True)
 w,g,ix,U=eig(Y,P,mu,T)
 y=Yt[:,0]@U[0][:,ix[0]]
 a=(abs(y[:,:d])**2).mean(axis=0).T
 e=np.mean((y[:,:d].conj()*y[:,d:]).imag,axis=0).sum(axis=0)
 if g.max()>1e-8:raise ValueError("unstable multiplier")
 pred=-w[0,:,None]*a/e[:,None]
 slope=(w[1:1+d]**2-w[1+d:]**2).T/(2*eps)
 return slope,slope/slope.sum(axis=1,keepdims=True),w[0],g.max(),np.max(abs(pred-slope)),a/a.sum(axis=1,keepdims=True)
if __name__=='__main__':
 for mu in levels()[0][1:]:
    for j in (1,2):
        for P in (O,E):
            try:A,B,w,g,res,_=slopes(j,.06,mu,P)
            except ValueError:
                print("unstable",mu,j,P.shape[1])
                continue
            print('mu %.4f pump %d d %d g %.6f err %.3g'%(mu,j,P.shape[1],g,res),'scale',A.sum(axis=1).round(3),'weights',B[:,-2:].round(3).ravel())
