import numpy as np
from itertools import product
from scipy.special import roots_jacobi, k1
from scipy.integrate import solve_ivp

def weights():
    # Evaluate component of twice-projected tensor norm for full 625 via counter Fourier and equal group factors
    W=np.zeros((3,3,3,3))
    for i,j,k in product(range(-2,3),repeat=3):
        l=-i-j-k
        if abs(l)<=2:
            W[abs(i),abs(j),abs(k),abs(l)]+=171/32/25/(1+(i!=0))
    return W
def angles(n):
    # t² on S3
    x,w=roots_jacobi(n,.5,-.5)
    return (1+x)/2,w/sum(w)
loop=1/(16*np.pi**2)
def response(c,W,n=24,m=None,r=1.,eps=None):
    c=np.asarray(c)
    x,w=angles(n)
    h=(1-x)/3
    q2=1+(c[:,None]**2-1)*x
    G=1/(q2*c[:,None])
    if m is not None:
        z=np.array(m)[:,None]*np.sqrt(q2)*r/c[:,None]
        G*=z*k1(z)
    s=np.einsum('ijkl,jm,km,lm->im',W,G,G,G)
    # finite-difference 1-cos(p t) and spatial average 1-sinc(p r_space)
    if eps is not None:
        x=x*np.sinc(eps*r*np.sqrt(x)/(2*np.pi))**2
        y=eps*r*np.sqrt(3*h)
        h=h*(1-y*y/20+y**4/840-y**6/60480)
    return np.column_stack((s@(w*x),s@(w*h)))*(2/3)*loop**2
def drift(c,W,**kwargs):
    z=response(c,W,**kwargs)
    return z[:,1]-np.asarray(c)**2*z[:,0]
def jac(W):
    e=1e-5
    return np.column_stack([(drift(np.sqrt(1+v),W)-drift(np.sqrt(1-v),W))/(2*e) for v in e*np.eye(3)])
if __name__=='__main__':
    W=weights()
    print('sums',W.sum((1,2,3)))
    assert np.allclose(W.sum((1,2,3)),[3249/800,1539/400,513/160])
    print('contraction',W.sum((2,3)))
    c=np.array([1.,.9,1.1])
    print('response',response(c,W))
    for n in [8,16,32,64]:
        print('n',n,'IR drift',drift(c,W,n=n))
    print('Jacobian',jac(W))
    L=W.sum((2,3));L=np.diag(L.sum(axis=1))-L
    print('analytic error',np.max(abs(jac(W)+L*loop**2/6)))
    print('rates',np.linalg.eigvals(-jac(W)))
    for mass in [[.1,1,4],[1,1,1],[2,.3,.8]]:
        print('mass',mass,'response',drift(c,W,m=mass),'FD discrepancy',
              np.max(abs(drift(c,W,m=mass)-drift(c,W,m=mass,eps=.001))))
    same=W*np.array([[[[i==j==k==l for i in range(3)]for j in range(3)]for k in range(3)]for l in range(3)])
    print('equal cone',drift(np.full(3,1.3),W),'self-only',drift(c,same))
    rng=np.random.default_rng(495)
    total=0
    for i in range(200):
        z=np.exp(rng.uniform(-1,1,3))
        d=drift(z,W,n=48)
        assert d[np.argmin(z)]>0 and d[np.argmax(z)]<0
        total+=1
    print('extreme speeds restore',total)
    def run(time):
        return np.sqrt(solve_ivp(lambda t,x:drift(np.sqrt(x),W),(0,time),c*c,rtol=1e-10,atol=1e-12).y[:,-1])
    for t in [1.,10.,100.,1000.,1.e4,1.e5]:
        print('fixed shape flow',t,run(t))
