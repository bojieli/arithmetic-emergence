import numpy as np
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
B=.95;c=B**.5
m=np.array([.4156269377774534,.3594356706798569])[:,None,None]
u=np.linspace(-200,500,70001);l=np.clip(1-abs((c*u-128)/32),0,1);F=l**3*(10-15*l+6*l*l)
t=np.r_[0,48,84,np.arange(96,169,2),200,240,256]
v,w=np.polynomial.legendre.leggauss(48)
dx=np.r_[v*24,66+v*42,-66+v*42]
wt=np.r_[24*w,42*w,42*w]
a=[]
for b in [0,-.2,.25]:
    rho=1+b*F
    g=cumulative_trapezoid(rho**2-1,u,initial=0)/2
    x=dx+c*np.interp(t,u+g,g)[:,None]
    z=t[:,None]-x/c
    G=np.interp(z,u,g)
    a.append(np.stack([x-c*G,t[:,None]+G,((1+np.interp(z,u,rho)**2)/2)**2]))
X,T,V=np.concatenate(a,axis=1)
def objective(p):
    width,chirp,ar,ai,_=p
    W=width*np.sqrt(B*256/m)
    Z=1+1j*(1+1j*chirp)*B*T/m/W**2
    s=W*np.abs(Z); y2=(X/s)**2
    shape=1+(ar+1j*ai)*(16*y2**2-48*y2+12)/np.sqrt(384)*(np.abs(Z)/Z)**4
    e=(V*wt*m**2*np.exp(-y2)*abs(shape)**2/s).sum(axis=0)
    area=e[:,:48].sum(axis=1)
    tot=e.sum(axis=1)
    return np.r_[area/tot,area/tot[0]]
p=np.array([1.,1.,0.,0.,.77])
def report(p):
    print(p,objective(p).reshape(2,3,-1).min(axis=-1))
report(p)
for bound in [0,.12]:
    sol=minimize(lambda x:-x[-1],p,method='SLSQP',bounds=[(.88,1.15),(.6,1.65),(-bound,bound),(-bound,bound),(.70,.95)],constraints={'type':'ineq','fun':lambda x:objective(x)-x[-1]},tol=1e-8)
    print(sol.message)
    p=sol.x
    report(p)
    if min(objective(p))>=.807:break
np.savetxt('params.txt',p[:4],fmt='%.7f')
