from verify import *
def shot(j,amp,pin,mu,P,cycles=1,n=480):
 T,f=orbit(j,amp)
 T*=cycles
 def evolve(t,y):
    z=force(y[:5])
    return np.r_[y[5:],-z+(z.mean() if pin else 0)]
 g=solve_ivp(evolve,[0,T],np.r_[f(0),np.zeros(5)],rtol=1e-12,atol=1e-14,dense_output=True,method='DOP853')
 a=1/(2-2**(1/3))
 u=np.r_[0,np.cumsum([a,1-2*a,a]*n)]/n*T
 H=hess(g.sol(u)[:5].T,mu,P)
 d=P.shape[1]
 S=np.array([[1,.8,1.2],[1,1.2,.8],[1,1,1]])[:,-d:]**2
 eps=1.e-5
 Y=mono(H,T,np.array([0,eps,eps,eps,-eps,-eps,-eps]),np.vstack([S[0],S,S]))
 w0=np.sqrt(mu+np.diag(P.T@M@P))
 # positive-frequency self projection of the outgoing amplitude in the original basis
 z=np.r_[np.eye(d),-1j*np.diag(w0)]
 b=Y@z
 c=.5*(b[:,:d]+1j*b[:,d:]/w0[None,:,None])
 p=np.diagonal(c,axis1=1,axis2=2)
 w=w0-np.angle(p*np.exp(1j*w0*T))/T
 rate=(w[1:4]**2-w[4:]**2)/(2*eps)
 delta=lambda A:np.abs(np.sqrt(A[:, -1])-np.sqrt(A[:, -2]))
 return delta(rate),delta(rate/rate[2]),abs(p[0]),g.y[:5,-1].mean()
if __name__=='__main__':
 mu=levels()[0][1]
 for j in (1,2):
    for P in (O,E):
        print('pump, dimension',j,P.shape[1])
        for amp in [.01,.03,.06,.1]:
            for pin in [True,False]:
                d,r,p,g=shot(j,amp,pin,mu,P)
                print(amp,'pin',pin,'mean %.5f'%g,'raw',d.round(6),'norm',r.round(6),'overlap',p.round(4))
