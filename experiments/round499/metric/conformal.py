import numpy as np
from derive import prof
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
import sys
sys.path.insert(0,'../../round484/cone')
from symmetry import graph
V,M=graph(25)
def force(X):return X*(M@(X*X))/2
def dot(x,y):return x@y-2*x[0]*y[0]
def mapc(x,b,rho):
    u=1-2*dot(x,b)+dot(x,x)*dot(b,b)
    return rho/u,rho*(x-b*dot(x,x))/u
def check():
    # exactly nonlinear by taking initial X and Xdot and integrating a local homogeneous ODE
    rng=np.random.default_rng(499)
    X=1+.2*rng.normal(size=25)
    P=.1*rng.normal(size=25)
    sol=solve_ivp(lambda t,y:np.r_[y[25:],-force(y[:25])],(0,2),np.r_[X,P],dense_output=True,rtol=1e-13,atol=1e-14)
    pos=np.array([.65,.01,.35,.32])
    b=np.array([.03,-.05,.045,.1])
    for trial in ['null','nonlinear','omitted']:
        def field(x):
            r,y=mapc(x,b,.88)
            if trial=='null':return r*(1+.1*np.cos(y[0]-y[1]))*np.ones(25)
            return r*sol.sol((x if trial=='omitted' else y)[0])[:25]
        print('PDE residual',trial)
        for h in [.08,.04,.02,.01,.005]:
            e=force(field(pos))
            for s,d in zip([1,-1,-1,-1],np.eye(4)):
                e+=s*(field(pos+h*d)-2*field(pos)+field(pos-h*d))/h**2
            print(h,max(abs(e)))
def core(tag,other,D):
    A=prof[other][0]
    rho=1-A/D
    g=-A/D**2
    u=g/(2*rho)
    w={'a':'0.394591845','b':'0.407'}[tag]
    a=np.load('../../round466/native/native_'+w+'_4.npz')
    X=CubicSpline(a['r'],a['X']-1)
    P=CubicSpline(a['r'],a['P'])
    z=np.linspace(-40,40,3201)
    r=rho*abs(z)
    W=np.exp(4j*np.pi*np.arange(5)/5)
    # At t=0, axial SCT y_z=ρ z/(1-u z), Ω=ρ/(1-u z)^2
    R=r/(1-u*z)
    om=rho/(1-u*z)**2
    def norm(y):return np.linalg.norm(y)
    def charge(y):return np.sum(abs(y)**2,axis=1)
    def center(y):
        q=charge(y)
        return np.trapezoid(q*z,z)/np.trapezoid(q,z)
    f=rho*(X(r)@W)
    hn=om[:,None]*(X(R)@W)
    p=rho**2*(P(r)@W)
    kn=(om[:,None]**2)*(P(R)@W)
    I=charge(f)
    lin=g/(2*rho)*(np.trapezoid(z*z*I,z)+2*z[-1]**3*I[-1])/np.trapezoid(I,z)
    print(tag+other,D,'gradient',g,'δX',norm(hn-f)/norm(f),'δP',norm(kn-p)/norm(p),'centroid',center(hn)-center(f),'linear',lin)
if __name__=='__main__':
    check()
    for d in [120,180,220,260]:
        for t,u in ['aa','bb','ab','ba']:core(t,u,d)
