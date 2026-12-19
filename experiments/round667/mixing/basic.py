import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
from itertools import product
W=np.roll(np.eye(5),1,axis=1)
M=(2*np.eye(5)-W-W.T)/8
theta=2*np.pi*np.arange(5)[:,None]/5
E=np.column_stack([np.ones(5),np.sqrt(2)*np.cos(theta*[1,2])])/np.sqrt(5)
O=np.sqrt(2/5)*np.sin(theta*[1,2])
def levels():
 v=np.array(list(product(range(5),repeat=3)))
 I=np.eye(125)
 x=I[((v+[1,0,0])%5)@[25,5,1]]
 y=I[((v+[0,1,0]+v[:,0,None]*[0,0,1])%5)@[25,5,1]]
 return np.unique(np.round(np.linalg.eigvalsh((4*I-x-x.T-y-y.T)/8),13),return_counts=True)
def force(x):
 return x*(M@(x*x))*.5
def orbit(pump,amp):
 a=E[:,pump];b=E[:,3-pump]
 freq=np.sqrt(a@M@a)
 def half(z,save=False):
    def evolve(t,y):
        f=force(y[:5])
        return np.r_[y[5:],f.mean()-f]
    x=1+amp*np.sqrt(5)*(a+b*z[0])
    y=solve_ivp(evolve,[0,z[1]],np.r_[x,np.zeros(5)],rtol=1e-12,atol=1e-14,method='DOP853',dense_output=save)
    if save:return y
    return E[:,1:].T@y.y[5:,-1]/amp
 z=root(half,[0,np.pi/freq],tol=1e-11)
 assert np.max(abs(half(z.x)))<1e-10
 y=half(z.x,True)
 T=2*z.x[1]
 def prof(t):
    return y.sol(np.minimum(t,T-t))[:5].T
 return T,prof
def potential(x):return ((x*x)@M@(x*x))/40
def hess(x,mu,P):
 H=x[:,:,None]*M*x[:,None,:]+np.eye(5)*(((x*x)@M)/2+mu*x*x)[:,:,None]
 return P.T@H@P
if __name__=='__main__':
 print(levels())
 for j in [1,2]:
    for amp in [.001,.01,.03,.06,.1,.15]:
        t,x=orbit(j,amp)
        print(j,amp,t,potential(x(0)),x(0))
