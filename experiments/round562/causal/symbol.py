import numpy as np
from scipy.optimize import minimize_scalar
from math import cosh,sqrt,pi
def b(z):
    s=np.sin(z/2)
    return 2*s*np.sqrt(1+s*s/3)
def bp(z):
    u=np.sin(z/2)**2
    return np.cos(z/2)*(1+2*u/3)/np.sqrt(1+u/3)
def bpp(z):
    s=np.sin(z/2)
    return -2*s**3*(4+s*s)/(9*(1+s*s/3)**1.5)
def bppp(z):
    u=np.sin(z/2)**2
    return -u*np.cos(z/2)*(12+5*u+2*u**2/3)/(9*(1+u/3)**2.5)
M=2*cosh(1.25)*sqrt(1+cosh(1.25)**2/3)
C=1/36+5.6/(2.5**5*(1-1/2.5**2))
print('M and C',M,C)
assert M<5.6 and C<.1
x=np.linspace(-pi,pi,100001)
u=np.sin(x/2)**2
for fun,der in [(b,bp),(bp,bpp),(bpp,bppp)]:
    diff=np.max(abs(fun(x+1e-7j).imag/1e-7-der(x)))
    print('complex step derivative error',diff)
    assert diff<1e-12
assert np.max(abs(bp(x))+4*u*u/9)<1+5e-15
assert np.max(abs(bppp(x))-4*u/3)<1e-15
for y in [1,.75,.5,.25,.125,.0625,.03125,.015625,.0078125]:
    K=abs(b(x+1j*y).imag)
    loc=abs(x[K.argmax()])
    fit=minimize_scalar(lambda z:-abs(b(z+1j*y).imag),bounds=(loc-.001,loc+.001),method='bounded',options={'xatol':1e-13})
    print('scalar',y,fit.x/y,(-fit.fun/y-1)/y**4,'limit',1/45)
    assert -fit.fun<=y*(1+y**4/10)
def omega(z):
    # distinct expression from fourth-order symbol
    u=np.sin(z/2)**2
    return np.sqrt(np.sum(4*u*(1+u/3),axis=-1))
rng=np.random.default_rng(562)
n=rng.normal(size=(100000,3))
n/=np.linalg.norm(n,axis=1)[:,None]
s=rng.uniform(.002,1,size=(len(n),1))
z=rng.uniform(-np.pi,np.pi,n.shape)+1j*n*s
bound=np.linalg.norm(b(z).imag,axis=1)
w=abs(omega(z).imag)
assert np.all(w<=bound+1e-13)
assert np.all(bound<=s[:,0]*(1+s[:,0]**4/10))
print('3D random contraction checks',len(w))
for d in ([1,0,0],[1,1,0],[1,1,1],[1,2,-3]):
    n=np.array(d)/np.linalg.norm(d)
    target=np.sum(n**6)/45
    for y in [.5,.125,.03125]:
        z=(1+1j)*n*y
        low=(abs(omega(z).imag)/y-1)/y**4
        ub=[]
        for a in np.abs(n)*y:
            peak=minimize_scalar(lambda u:-b(u+1j*a).imag,bounds=(0,np.pi),method='bounded',options={'xatol':1e-13})
            ub.append(peak.fun)
        upper=(np.linalg.norm(ub)/y-1)/y**4
        print('direction',d,'angle',y,'test, component estimate, asymptotic',low,upper,target)
weights=[73920,13860,-9240,-2464,2016,264,-231]
m0=.75+6*sum(map(abs,weights))/625000
mw=.75+6*sum(map(abs,weights))/625000*np.exp(16/5)
print('M0,Mw,L/A²',m0,mw,m0/2+mw)
mstar=.75+sum((4+2*np.cosh(j/5))*abs(w)/625000 for j,w in zip([1,4,6,9,11,14,16],weights))
print('using actual hops and cosh',mstar,mstar+m0/2)
