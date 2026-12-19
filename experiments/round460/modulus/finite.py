from common import *
def run(p,a,dt):
    m,u,H=system(p,a)
    A=np.array([.08,.04,.02,.01,.005])
    X=np.zeros((2,len(A),p,p),complex) # rule,batch,k,x
    X[:,:,a]=X[:,:,-a]=u*A[:,None]
    P=X*0
    X[:,:,0]=1
    P[:,:,a]=-1j*X[:,:,a]
    P[:,:,-a]=1j*X[:,:,-a]
    q=signed(p,np.arange(p))
    T=(-1.)**q[:,None]
    def mul(x,y):
        return sum(x[...,i:i+1,:]*np.roll(y,i,axis=-2) for i in range(p))
    def force(x):
        return -.5*mul(x,np.einsum('kij,...kj->...ki',H,mul(x,x)))
    def accel(X):
        f=force(X)
        f[1]=(f[1]+T*force(T*X[1]))*.5
        return f
    def J():
        return (P.conj()*X*(-1j*q[:,None])).real.sum((-2,-1))/p
    j=J()
    acc=accel(X)
    for s in range(round(2/dt)):
        P+=.5*dt*acc
        X+=dt*P
        acc=accel(X)
        P+=.5*dt*acc
    err=np.sqrt((abs(X[0]-X[1])**2).sum((-2,-1))/p)
    dJ=abs(J()-j)
    return err,dJ[0],np.max(dJ[1]/j[1])
if __name__=='__main__':
    for p,a in cases():
        print('p a n*',p,a,nstar(p,a))
        for dt in [.025,.0125,.00625]:
            err,dJ,drev=run(p,a,dt)
            print('dt, lift max relative J error',dt,'%.3g'%drev)
            for name,y in [('abs field',err),('abs torque integral',dJ)]:
                print(name, ' '.join('%.6g'%i for i in y),'exponents',np.round(np.log2(y[:-1]/np.maximum(y[1:],1.e-40)),4))
