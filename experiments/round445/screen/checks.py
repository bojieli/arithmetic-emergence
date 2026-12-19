from screen import *
rng=np.random.default_rng(15)
for mode in ('mass','cw'):
    G=b.Grid(3,5,.25)
    configure(G,MU,mode)
    Y=rng.normal(1,.12,(G.n,5))
    u=rng.normal(.1,.15,(G.n,5))
    w=.378
    X=np.hstack((Y,u))
    def energy(X):
        E,_,_,gy,gu=b.energy(G,X[:,:5],X[:,5:],w=w)
        return E-w*w*(G.w[:,None]*X[:,5:]**2).sum()/5,np.hstack([gy,gu]).ravel()
    z=rng.normal(size=X.shape)
    h=1e-5
    Ep,gp=energy(X+h*z)
    Em,gm=energy(X-h*z)
    E,g=energy(X)
    H=b.sparse_hessian(G,Y,u,w).toarray()
    grad=abs((Ep-Em)/(2*h)-g@z.ravel()/5)
    Hess=np.max(abs((gp-gm)/(2*h)-H@z.ravel()))
    print(mode,grad,Hess)
    assert grad<1e-6 and Hess<1e-6
for fn in ('mass-1.0-200.0-0.25.npz','cw-1.0-200.0-0.25.npz','mass-0.5-400.0-0.25.npz','cw-0.5-400.0-0.25.npz'):
    mode,f,R,h=fn[:-4].split('-')
    G=b.Grid(3,float(R),float(h))
    configure(G,MU*float(f),mode)
    q=np.load(fn)
    H=b.sparse_hessian(G,q['Y'],q['u'],q['w'])
    v=np.hstack([np.zeros_like(q['Y']),G.w[:,None]*q['u']]).ravel()
    dJ=q['J']/q['w']+4*q['w']**2/5*(v@b.splu(H).solve(v))
    J1,J2=[b.newton(G,q['Y'],q['u'],w=q['w']+dw,tol=1e-12)['J'] for dw in (1e-6,-1e-6)]
    print(fn,dJ,(J1-J2)/2e-6)
    assert abs((J1-J2)/2e-6/dJ-1)<1e-5
