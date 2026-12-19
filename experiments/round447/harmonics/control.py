from power import *
rng=np.random.default_rng(7481)
# independent position-space adjacency and local force
def hop(X):
    return (4*X-np.roll(X,1,axis=1)-np.roll(X,-1,axis=1)-np.stack([np.roll(X[:,x],x,axis=1)+np.roll(X[:,x],-x,axis=1) for x in range(5)],axis=1))/8
def grad(X):return .5*X*hop(X*X)
def coeff(F):
    return np.hstack([np.mean(F*(v**(-k))[:,None,:],axis=(0,2)) for k in (2,3)])
errs=[]
for _ in range(25):
    Y,u=rng.normal(size=(2,1,5))
    b=rng.normal(size=10)+1j*rng.normal(size=10)
    v=np.exp(2j*pi*(2*np.arange(5)[None,:]/5-np.arange(17)[:,None]/17))
    X=Y[:,:,None]+np.sqrt(2)*u[:,:,None]*v.real[:,None,:]
    dX=2*(v[:,None,:]**2*b[None,:5,None]+v[:,None,:]**3*b[None,5:,None]).real
    delta=.00001
    diff=(grad(X+delta*dX)-grad(X-delta*dX))/(2*delta)-delta**2*grad(dX)
    errs.append([np.max(abs(coeff(grad(X))-sources(Y,u)[0])),np.max(abs(coeff(diff)-hess(Y,u)[0]@b))])
print('max source and Hessian error',np.max(errs,axis=0))
assert np.max(errs)<1e-8
print('mu, 2ω and 3ω threshold, parity')
print(np.c_[mu,np.sqrt(mu)/2,np.sqrt(mu)/3,np.diag(W.T@W[[0,4,3,2,1]])])
