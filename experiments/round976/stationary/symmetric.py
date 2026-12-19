from predict import *
def evaluate(q,m=mesh):
    # symmetrize the two one-sided interpolation stencils at a calibration knot
    import integrate
    def smooth(x,y,u,n=16):
        i=np.arange(len(x))
        def side(j):
            ix=j.clip(8,len(x)-8)[:,None]+np.arange(-8,8)
            xi=x[ix]
            w=xi[:,:,None]-xi[:,None,:]
            k=np.arange(n);w[:,k,k]=1
            A=(u-x)[:,None,None]/w+(x[:,None,None]-xi[:,None,:])/w;A[:,k,k]=1
            return np.einsum('ij,ijk->ik',np.prod(A,axis=2),y[ix])
        return .5*(side(i)+side(i+1))
    old=integrate.interp
    integrate.interp=smooth
    ans=[predict(q,m,d)for d in [.0001,.0002,.0004]]
    integrate.interp=old
    return ans
if __name__=='__main__':
    for q in 'lmp':
        for a in evaluate(q):print(q,stats(a[1]).round(4))
