from anchor import *
def interpolated(m,x,ids):
    t,d,g=shortlist2(x,m,ids)
    H=m.T[:,t:t+len(x),ids,:]
    def cost(q):
        z=np.einsum('i,ijkc->jkc',m.weights(q),H).reshape(x.size,15)
        y=x.ravel()
        # penalize unphysical coefficients
        a=np.vstack([z,1e-5*np.eye(15)[:,1:]@np.eye(15)[1:]])
        b=np.r_[y,np.zeros(15)]
        sol=np.linalg.lstsq(a,b,rcond=None)[0]
        return np.linalg.norm(a@sol-b),sol[0]
    d=minimize_scalar(lambda q:cost(q)[0],bounds=(d-.4,d+.4),method='bounded').x
    return t,d,cost(d)[1]
