import sys
sys.path.insert(0,'../../round830/planar')
from grid import *
from checks import score
def run(n,seed,m,method,arm):
    path=lattice(n,np.random.default_rng([830,n,seed])).ravel()
    rng=np.random.default_rng([842,n,seed])
    proposals=rng.integers(0,2*n,size=m)
    dr=rng.choice([-1,1],size=m)
    rotations=rng.integers(1,n,size=m)
    lines=np.arange(2*n*n).reshape(2,n,n)
    lines[0]=lines[0].T.copy()
    lines=lines.reshape(2*n,n)
    A,G,S=solve(n,path)
    orig=A.trace(axis1=1,axis2=2).mean()/2
    attempts=accepted=pos=0;work=0;gross=0;wins=0
    for l,step,rot in zip(proposals,dr,rotations):
        j=lines[l]
        if method=='shift':new=np.roll(path[j],rot)
        elif method=='copy':new=path[lines[(l//n)*n+(l+step)%n]]
        elif method=='redraw':new=bridge(n,rng)
        else:raise ValueError
        if np.array_equal(path[j],new): continue
        attempts+=1
        if arm=='all':
            path[j]=new;accepted+=1
            continue
        B=(T[new]-T[path[j]]).T
        Y=S[:,j,:]
        cost=(B[:,:,None]*Y**2).sum(axis=(1,2)).mean()/(2*n*n)
        if arm=='strict' and cost>=-1e-12:continue
        Q=G[:,j[:,None],j[None,:]]
        I=np.eye(n)
        D=np.linalg.solve(I+B[:,:,None]*Q,B[:,:,None]*I)
        delta=(Y.swapaxes(1,2)@D@Y)/(n*n)
        loss=delta.trace(axis1=1,axis2=2).mean()/2
        assert loss<=cost+1e-11
        if loss>=-1e-12: continue
        work+=cost;gross+=max(cost,0);pos+=int(cost>1e-12)
        X=G[:,:,j]
        A+=delta
        Z=X@D
        S-=Z@Y
        G-=Z@X.swapaxes(1,2)
        path[j]=new;accepted+=1
    K,F,H=solve(n,path)
    if arm!='all':
        assert np.max(abs(K-A))<1e-9
        assert np.max(abs(S-H))<1e-9
    audit(n,path,K,H)
    return path,[attempts,accepted,pos,work,gross,orig,*stat(n,path,K),*score(n,path)]
if __name__=='__main__':
    n,count,m=map(int,sys.argv[1:4])
    with open(f'data{n}.txt','w') as f:
        print('seed method arm attempts accepts positive work gross initial x y xy k gap label common eq visits line trace mismatch parallel trans branch W Wmax',file=f)
        for seed in range(count):
            for method in ['shift','copy','redraw']:
                for arm in ['all','trace','strict']:
                    path,z=run(n,seed,m,method,arm)
                    print(seed,method,arm,*z,file=f,flush=True)
                    print(seed,method,arm,*path)
