import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(381)
def features(r,J,S):
    t=np.trace(S,axis1=-2,axis2=-1)
    return np.stack([r*r,2*r*t,(J*J).sum(-1),t*t,(S*S).sum((-2,-1))],axis=-1)
def split(r,J,S,n,s,d):
    P=np.eye(3)-n[:,:,None]*n[:,None,:]
    A=P@S@P
    h=A-.5*np.trace(A,axis1=-2,axis2=-1)[:,None,None]*P
    t=np.trace(S,axis1=-2,axis2=-1)
    wave=(1-d/2)*(r-t)**2+d*(h*h).sum((-2,-1))
    C=d*(.5*(1+s*s)*r*r+r*t-2*(J*J).sum(-1))
    return wave+(1-s*s)*C
def covariant(f,d):return f@np.array([1,d-1,-2*d,1-d,d])
def unit(n):
    v=rng.normal(size=(n,3))
    return v/np.linalg.norm(v,axis=1)[:,None]
N=4096
n=unit(N)
P=np.eye(3)-n[:,:,None]*n[:,None,:]
w=rng.normal(size=(N,3,3))
A=P@((w+w.transpose(0,2,1))/2)@P
r=rng.normal(size=N)
j=(P@rng.normal(size=(N,3,1))).squeeze(-1)
for s in (rng.uniform(-1.4,1.4,N),np.ones(N)):
    J=j+(s*r)[:,None]*n
    S=A+s[:,None,None]*(j[:,:,None]*n[:,None,:]+n[:,:,None]*J[:,None,:])
    err=np.abs((S@n[:,:,None])[:,:,0]-s[:,None]*J).max()
    assert err<1e-10
    F=features(r,J,S)
    diffs=[]
    for d in [0,.2,1,1.9,2]:
        diffs.append(abs(split(r,J,S,n,s,d)-covariant(F,d)).max())
    print('null' if np.all(s==1) else 'off-shell', 'max conservation',err,'max numerator',max(diffs))
    assert max(diffs)<1e-10
v=rng.uniform(0,.999,(N,1))*unit(N)
s=(n*v).sum(-1)
M=features(np.ones(N),v,v[:,:,None]*v[:,None,:])
basis=np.array([[0,1,-2,0,0],[0,0,0,-1,1]]).T
sv=np.linalg.svd(M,compute_uv=False)
print('flow singular values',sv)
print('basis max error',abs(M@basis).max())
assert (sv>sv[0]*1e-10).sum()==3 and abs(M@basis).max()<1e-10
coeff=np.array([.6,0])
diag=split(np.ones(N),v,v[:,:,None]*v[:,None,:],n,s,1)+(1-s*s)*(M@basis@coeff)
err=abs(diag-(1-(v*v).sum(-1))**2).max()
assert err<1e-10
print('moving numerator max error',err)
# n=e_z, s=0. Bilinear response of rest and a transverse massless beam by polarization.
r=np.array([1.,1.,2.]); J=np.array([[0.,0,0],[1.,0,0],[1.,0,0]])
S=np.zeros((3,3,3)); S[1:,0,0]=1
n=np.tile([0.,0,1.],(3,1)); s=np.zeros(3)
for lam,mu in [(0,0),(.6,0),(0,1),(1.5,0)]:
    add=features(r,J,S)@basis@np.array([lam,mu])
    k=split(r,J,S,n,s,1)+add
    static=(k[2]-k[1]-k[0])/(2*k[0])
    rad=split(r*0,J*0,S,n,s+1,1)[1]+0*add[1]
    assert abs(static-(1+lam))<1e-10 and abs(rad-1)<1e-10
    print('lambda mu static null(xx)',lam,mu,static,rad)
def shell(m):
    z,w=leggauss(m);phi=np.arange(2*m)*np.pi/m
    x=np.sqrt(1-z[:,None]**2)*np.exp(1j*phi)
    return .2*np.stack([x.real,x.imag,z[:,None]+np.zeros_like(x.real)],axis=-1).reshape(-1,3), np.repeat(w/(4*m),2*m)
def pulse(m,R):
    z,w=leggauss(4*m);t=(1+z)/2
    f=np.sin(np.pi*t)**4
    dd=2*np.pi**2*(np.cos(2*np.pi*t)-np.cos(4*np.pi*t))
    p,weights=shell(m)
    u=p[:,None,:]-p[None,:,:]+[0,0,R]
    r2=(u*u).sum(-1);G=1/(4*np.pi*np.sqrt(r2))
    dG=G*(3*(u[:,:,0]**2+u[:,:,1]**2)/r2-2)/r2
    return np.array([.5*(w@(f*dd))*(weights@dG@weights),-.5*(w@(dd**2))*(weights@G@weights)])
R=np.array([2.,3.,4.])
expected=np.stack([2*(5*np.pi**2/8)/(4*np.pi*R**3),-4*np.pi**4/(4*np.pi*R)],axis=1)
for m in (3,5,8,12):
    L=np.array([pulse(m,i) for i in R])
    rel=abs(L/expected-1).max()
    print('order',m,'max relative error',rel)
sv=np.linalg.svd(L/np.linalg.norm(L,axis=0),compute_uv=False)
print('leakage matrix\n',L,'\nnormalized singular values',sv)
assert sv[-1]>sv[0]*1e-9 and rel<1e-8
print('lambda=.6 leakage',L@coeff)
