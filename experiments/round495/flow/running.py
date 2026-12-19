from flow import *
def test(mix,tol):
    T=np.zeros((2,)*4)
    for u in product(range(2),repeat=4):
        if sum(u)%2==0:
            T[u]=mix if sum(u)==2 else 1.
    # time t=log(1+ell), scale couplings by 1+ell
    y=np.r_[T.ravel(),.81,1.21]
    def rhs(t,y):
        c=np.sqrt(y[-2:])
        Z=y[:-2].reshape((2,)*4)
        d=np.sqrt(2/(c[:,None]*c[None,:]*(c[:,None]+c[None,:])))
        R=(Z*d).reshape(4,4)
        r=(R@R.T).reshape(Z.shape)
        b=-loop*(r+r.transpose(0,2,1,3)+r.transpose(0,2,3,1))
        return np.r_[(Z+b).ravel(),np.exp(-t)*drift(c,Z*Z,n=16)]
    sol=solve_ivp(rhs,(0,24),y,t_eval=[0,1,3,5,10,15,20,24],rtol=tol,atol=tol*1e-2)
    assert sol.success
    S0=np.einsum('iijj',T)
    for t,y in zip(sol.t,sol.y.T):
        q=y[:-2].reshape((2,)*4)*np.exp(-t)
        assert q.min()>=0
        S=np.einsum('iijj',q)
        B=(S0-S)*1.1**3*loop/(12*.9**6)
        spread=(y[-1]-y[-2])/.4
        print('mix tol log(1+ell) S spread lower_bound',mix,tol,t,S,spread,np.exp(-B))
        assert spread>np.exp(-B)-1.e-12
    return spread
if __name__=='__main__':
    for mix in [0.,.1,.25]:
        a=test(mix,1.e-8)
        b=test(mix,1.e-10)
        assert abs(a-b)<1.e-9
