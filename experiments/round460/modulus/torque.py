from common import *
def run(p,a,dt):
    m,u,H=system(p,a)
    A=np.array([.08,.04,.02,.01,.005,.0025,.00125])
    X=np.zeros((len(A),p,p),complex)
    X[:,a]=X[:,-a]=u*A[:,None]
    P=X*0
    X[:,0]=1
    P[:,a]=-1j*X[:,a]
    P[:,-a]=1j*X[:,-a]
    q=signed(p,np.arange(p))
    # Build an explicit trilinear tensor of ordered labels grouped by output k and winding class.
    i,j,k=np.indices((p,p,p)).reshape(3,-1)
    b=(i+j+k)%p
    d=q[i]+q[j]+q[k]-q[b]
    # Only ±p torque terms survive. Group the first two factors by *integer* sum.
    pairs=[[((l-j)%p,j) for j in range(p) if q[(l-j)%p]+q[j]==l] for l in range(1-p,p)]
    def accel(X):
        # Z_l = H_l Σ_{i+j=l} X_i X_j
        Z=np.zeros((len(A),2*p-1,p),complex)
        for t,pair in enumerate(pairs):
            Z[:,t]=sum(X[:,i]*X[:,j] for i,j in pair)@H[(t+1-p)%p]
        f=np.zeros_like(X)
        wrap=np.zeros_like(X)
        for s in range(p):
            out=(s+np.arange(1-p,p))%p
            v=-.5*X[:,s,None,:]*Z
            w=q[s]+np.arange(1-p,p)!=q[out]
            for sl in [slice(0,p),slice(p,None)]:
                f[:,out[sl]]+=v[:,sl]
                wrap[:,out[sl]]+=v[:,sl]*w[sl,None]
        torque=(wrap.conj()*X*(-1j*q[:,None])).real.sum((-2,-1))/p
        return f,torque
    acc,work=accel(X)
    total=.5*dt*work
    for s in range(round(2/dt)):
        P+=.5*dt*acc
        X+=dt*P
        acc,work=accel(X)
        P+=.5*dt*acc
        total+=dt*work
    return abs(total-.5*dt*work)
if __name__=='__main__':
    for p,a in cases():
        for dt in [.0125,.00625]:
            t=run(p,a,dt)
            print(p,a,dt,t,np.log2(t[:-1]/t[1:]))
