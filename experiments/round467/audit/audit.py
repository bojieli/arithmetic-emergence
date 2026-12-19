import sys
sys.path.insert(0,'../../round465/scalar')
from bound import bound
import numpy as np
from scipy.linalg import solve_banded
from scipy.integrate import quad,simpson
from scipy.optimize import brentq
def audit(B,a,L=20,n=4000):
    pars,sol=bound(B,a,L,2e-9)
    A,E0,Q0,w=pars[:4]
    h=L/np.sqrt(a)/n
    r=(np.arange(n)+.5)*h
    f,df,g,dg=sol.sol(r*np.sqrt(a))
    u,du,s,ds=a*f,a**1.5*df,a*g,a**1.5*dg
    def integral(y):return h*sumarray(r*r*y)
    U=u*u
    C=np.exp(2*B*s)
    K=integral(w*w*U)
    G=integral(C*du**2)
    F=integral(ds**2)+A**2/(n*h)
    M=integral(np.exp(2*s)*U)
    E=(K+G+F+M)/2
    # Phase chi = -v w zeta(r) cos(theta), Routhian source -d(U)/dr
    # multiply radial equation by r². Linear hats, midpoint coefficients
    pot=C*U
    d1=pot*r*r/h
    d2=h*pot*.5
    b=-r*r*2*u*du*h*.5
    rhs=np.r_[b,0]+np.r_[0,b]
    diag=np.r_[d1+d2,0]+np.r_[0,d1+d2]
    off=-d1+d2
    matrix=np.array([np.r_[0,off[1:]],diag[1:],np.r_[off[1:],0]])
    z=solve_banded((1,1),matrix,rhs[1:])
    phase=w*w*np.dot(rhs[1:],z)/3
    I=(G+F)/3+phase
    lower=(G+F)/3+K*integral(U)/integral(C*U)
    R=n*h
    extra=(integral(np.expm1(-4*s)*ds**2)+(A/4)*np.expm1(4*A/R)-A*A/R)/3
    return np.array([K/w,w,E,I,lower,(M+B*G)/A-1,(F-2*G)/E,(K-G-M)/E,A/E,I/E,A/I,lower/E,(I+extra)/E])
def sumarray(x):return x.sum()
def bending(B,t):
    def logn(z):
        if B=='GR':return 3*np.log1p(z/2)-np.log1p(-z/2)
        return B*z
    root=brentq(lambda z:z-np.exp(logn(t*z)),.5,1.5)
    def func(x):
        y=np.cos(x)
        delta=2*(logn(t*root*y)-logn(t*root))
        return 1/np.sqrt(1+np.expm1(delta)/np.sin(x)**2)-1
    return 2*quad(func,0,np.pi/2,epsabs=2e-13)[0]
if __name__=='__main__':
 print('B a L n Q omega E I lower source_err virial wave A/E I/E A/I lower/E matched_I/E')
 for B in (0,2):
    for a in (.001,.005,.02,.05):
        for L,n in [(20,2000),(20,4000),(30,12000)]:
            z=audit(B,a,L,n)
            print(B,a,L,n,*['%.11g'%x for x in z])
        for delta in (.01,.002):
            plus=audit(B,a*(1+delta),30,6000)
            minus=audit(B,a*(1-delta),30,6000)
            q,w,E,I=(plus-minus)[:4]
            print('derivative',B,a,delta,'dE/dQ / omega',E/q/z[1],'dI/dE',I/E)
 for B in (0,2,'GR'):
    for t in (1e-2,1e-3,1e-4,1e-5):
        angle=bending(B,t)
        print('ray',B,t,angle,(angle-4*t if B!=0 else angle)/t**2)
def background_test(a,c,B=2,n=10001):
    params,solution=bound(B,a,30,2.e-9)
    A,E,Q,w=params[:4]
    x=np.linspace(0.,30,n)
    f,df,g,dg=solution.sol(x)
    scale=np.exp((B-1)*c)
    r=x/np.sqrt(a)*scale
    U=np.exp(-B*c)*a*f
    V=np.exp(-B*c)*a**1.5*df/scale
    s=c+a*g
    S=a**1.5*dg/scale
    freq=np.exp(c)*w
    # direct derivative check away from boundary
    d=lambda y:np.gradient(y,r,edge_order=2)
    J=np.exp(2*B*s)*V
    residual=d(r*r*J)-r*r*(np.exp(2*s)-freq**2)*U
    source=r*r*(np.exp(2*s)*U*U+B*np.exp(2*B*s)*V*V)
    scalar=d(r*r*S)-source
    q=simpson(r*r*freq*U*U,x=r)
    energy=.5*(simpson(r*r*((freq**2+np.exp(2*s))*U*U+np.exp(2*B*s)*V*V+S*S),x=r)+r[-1]**3*S[-1]**2)
    return q/Q,energy/E,np.max(abs(residual))/np.max(abs(J*r)),np.max(abs(scalar))/np.max(source)
if __name__=='__main__':
 from scipy.integrate import simpson
 for a in (.005,.02):
    for c in (-.1,.1):
        for n in (10001,40001):
            print('background',a,c,n,*background_test(a,c,n=n))
