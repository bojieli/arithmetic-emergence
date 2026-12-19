from core import *
import core as c
rng=np.random.default_rng(391)
for mode in ['mass','cw']:
    c.mode=mode;c.mu=s.MU
    for c.alpha in [0,.42,1]:
        c.nq=20
        N=4
        X=rng.normal(size=(3,5,2*N))*.1;X[:,:,0]+=1
        v=rng.normal(size=X.shape)
        f,F,H=c.fitkernel(X,N,True)
        fp=c.fitkernel(X+1e-5*v,N)[0];fm=c.fitkernel(X-1e-5*v,N)[0]
        err=abs(q.flatten(fp-fm)/2e-5-(H@q.flatten(v).reshape(3,-1,1)).ravel()).max()
        print(mode,c.alpha,'jac',err); assert err<1e-7
for tag,w,mode in [('mbridge8',.33,'mass'),('c8',.33,'cw'),('m8',.37,'mass'),('high8',.394591845,'mass'),('high8',.407,'mass')]:
    p=np.load(tag+'_'+str(w)+'.npz')
    X,r=p['X'],p['r'];h=r[1]-r[0]
    c.mode=mode;c.nq=40
    N=8
    f,F=c.fitkernel(X,N)
    c.nq=20
    print(tag,w,'quadrature',abs(c.fitkernel(X,N)[0]-f).max())
    norm=lambda y:np.sqrt(4*np.pi*h/5*np.sum(abs(y*r[:,None])**2))
    P=-np.sqrt(2)*w*4*np.pi*h/5*np.sum(X[:,:,1]*F[1].imag*r[:,None]**2)
    f1,r1=seed(w,h,r[-1]+h/2,mode,1.)
    F1=q.kernel(f1,1)[1]
    print('work',P,'imag',np.sqrt(2)*norm(F[1].imag),'remainder',np.sqrt(2*sum(norm(F[i])**2 for i in range(N+1,3*N+1))),'switch',np.sqrt(2*sum(norm(F1[i])**2 for i in (2,3))))
