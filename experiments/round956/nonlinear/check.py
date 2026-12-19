import sys
sys.path.insert(0,'../../round942/front')
from sample import *
from scipy.sparse.linalg import cg
a=tour
n,N=a.shape
D=a-np.roll(a,1,axis=0)
M=(4*np.eye(N)-np.eye(N)[ids[:,1:]].sum(1))/8
gap=np.linalg.eigvalsh(M)[1]
if __name__=="__main__":print('gap, largest, mean stiffness, D², rms speed',gap,mass[-1],a.mean(),(D**2).mean(),np.sqrt(a.mean()))
def solve(K):
 def lap(x):
    v=x.reshape(a.shape)
    w=a*(np.roll(v,-1,axis=0)-v)
    return (np.roll(w,1,axis=0)-w+K*K*(4*v-sum(v[:,i] for i in ids[:,1:].T))/8).ravel()
 den=4*np.sin(np.pi*np.arange(n)/n)**2*a.mean()
 den=den[:,None]+K*K*mass[None,:]
 den[0,0]=np.inf
 def inv(x):
    return (np.fft.ifft(np.fft.fft(x.reshape(a.shape)@U,axis=0)/den,axis=0).real@U.T).ravel()
 m=n*N
 def cgsolve(b):
    x,info=cg(LinearOperator((m,m),lap),b.ravel(),M=LinearOperator((m,m),inv),rtol=1e-11)
    assert not info
    return x.reshape(a.shape)
 chi=cgsolve(D)
 c2=a.mean()-(D*chi).mean()
 print('K,c,lower,res',K,np.sqrt(c2),np.sqrt(max(c*c,a.mean()-(D**2).mean()/(K*K*gap))),np.linalg.norm(lap(chi)-D.ravel())/np.linalg.norm(D))
 if K!=10:return
 # axial correction with u=cos(kx), at k=1. Vary h of discrete derivatives at fixed scaled phase.
 ap=np.roll(a,1,axis=0)
 G=lambda v: a*np.roll(v,-1,axis=0)-ap*np.roll(v,1,axis=0)
 A=(a+ap)/2+G(chi)
 assert abs(A.mean()-c2)<1e-13
 psi=cgsolve(A-c2)
 # h² constant corrector for neutral mean-neutral quadratic force K*u*(M chi)*u_x
 phi=cgsolve(-2*K*(chi@M))
 print('rms chi,psi,phi',*(np.sqrt((p*p).mean()) for p in [chi,psi,phi]))
 ref=1.1
 def amp(x):
    u=ref*np.cos(x);v=-ref*np.sin(x)
    return u+h*chi*v+h*h*(-psi*u+phi*u*v)
 # traveling state one phase x=.77, homogeneous in yz
 x=.77
 for h in [.16,.08,.04,.02,.01,.005,.0025,.00125]:
    u=ref*np.cos(x);v=-ref*np.sin(x)
    w=amp(x)
    wt=c2*(-u-h*chi*v+h*h*(psi*u-4*phi*u*v))
    lap=(a*(np.roll(amp(x+h),-1,axis=0)-w)-ap*(w-np.roll(amp(x-h),1,axis=0)))/h**2
    # compute force without large constant cancellation
    q=2*K/h*w+w*w
    F=.5*(K/h+w)*(q@M)
    print('h,rms residual',h,np.sqrt(((wt-lap+F)**2).mean()))
if __name__=="__main__":
 for K in [.01,.02,.05,.1,.3,1,2,5,10,20,100]:solve(K)
if __name__=="__main__":
 d=np.full(N,N,dtype=int)
 d[0]=0
 for _ in range(6):
    d=np.minimum(d,1+d[ids[:,1:]].min(1))
 assert d.max()==6
 print('label distance histogram, mean square, gap lower bound',np.bincount(d),(d*d).mean(),1/(2*(d*d).mean()))
 print('K=10 speed lower with exact table D²',np.sqrt(a.mean()-(D**2).mean()*2*(d*d).mean()/100))
