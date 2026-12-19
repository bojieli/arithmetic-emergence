from align import *
from scipy.optimize import minimize_scalar
def start(n,seed,method):
    path=lattice(n,np.random.default_rng([830,n,seed])).ravel()
    rng=np.random.default_rng([842,n,seed]);m=320
    proposals=rng.integers(0,2*n,size=m);dr=rng.choice([-1,1],size=m);rotations=rng.integers(1,n,size=m)
    lines=np.arange(2*n*n).reshape(2,n,n);lines[0]=lines[0].T.copy();lines=lines.reshape(2*n,n)
    A,G,S=solve(n,path)
    for i,(l,step,rot) in enumerate(zip(proposals,dr,rotations)):
        j=lines[l]
        if method=='shift':new=np.roll(path[j],rot)
        elif method=='copy':new=path[lines[(l//n)*n+(l+step)%n]]
        elif method=='redraw':new=bridge(n,rng)
        if np.array_equal(path[j],new):continue
        B=(T[new]-T[path[j]]).T; Y=S[:,j,:]
        cost=(B[:,:,None]*Y**2).sum(axis=(1,2)).mean()/(2*n*n)
        Q=G[:,j[:,None],j[None,:]]
        def energy(t):
            D=np.linalg.solve(np.eye(n)+t*B[:,:,None]*Q,t*B[:,:,None]*np.eye(n))
            delta=(Y.swapaxes(1,2)@D@Y)/(n*n)
            return np.trace(delta.mean(0))/2
        if energy(1)<-1e-12:
            res=minimize_scalar(lambda t:-energy(t),bounds=(0,1),method='bounded')
            assert -res.fun>0
            return [i,cost,energy(1),res.x,-res.fun,-res.fun/(-energy(1))]
for m in ['shift','copy','redraw']:
    z=np.array([start(8,i,m) for i in range(16)])
    print(m,'first proposal index, instantaneous work, relaxed change, peak position, barrier, barrier/gain')
    print('min med max',np.quantile(z,[0,.5,1],axis=0))
