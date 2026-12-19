"""Independent folded boundary integrals enforcing fixed J or fixed E."""
import numpy as np
from scipy.integrate import solve_bvp
from scipy.interpolate import CubicSpline
z=np.load('../../round466/native/sol1.0.npz')
basew=float(z['w']);baseY=CubicSpline(z['r'],np.vstack([z['Y'],z['u']]),axis=1)
m=.4156269377774533
def M(k):
    u=np.roll(np.eye(5),1,axis=1)
    return (np.diag(4-2*np.cos(2*np.pi/5*np.arange(5)*k))-u-u.T)/8
B,C,D=map(M,(0,2,4))
R=240.
def solve(w,rho=1.,fixed='frequency',target=0.,tol=1e-8):
    r=np.linspace(0,R,481)
    amp=np.sqrt((m-w)/(m-basew))
    y=baseY(np.minimum(r*amp,300))
    y[:5]=1+amp*amp*(y[:5]-1);y[5:]*=amp**2
    def eq(r,Y,p):
        f=p[0];s,u,a,b,e,j=np.split(Y,[5,10,15,20,21])
        g=(s*s+u*u)/2;l=B@g;t=C@(s*u);k=D@(u*u)
        U=(g*l+s*u*t+.125*u*u*k)/2
        L=U+.5*(a*a+b*b+f*f*u*u)
        return np.vstack([a,b,s*l+u*t,u*l+s*t+.25*u*k-f*f*u,4*np.pi*r*r*L.mean(axis=0),4*np.pi*r*r*f*(u*u).mean(axis=0)])
    def quantities(hr):
        Q=4*np.pi*R*(rho-hr[:5].mean())
        return np.array([hr[20]+Q*Q/(8*np.pi*R),hr[21],Q])
    def bc(l,h,p):
        E,J,Q=quantities(h)
        delta={'frequency':p[0]-w,'charge':J-target,'energy':E-target}[fixed]
        return np.r_[l[10:],h[10:15]+(h[:5]-rho)/R,h[5:10],delta]
    y=np.vstack([y,np.gradient(y,r,axis=1),np.zeros_like(r),np.zeros_like(r)])
    out=solve_bvp(eq,bc,r,y,p=[w],S=np.diag([0.]*10+[-2.]*10+[0.]*2),tol=tol,max_nodes=7000)
    assert out.success,out.message
    return np.r_[out.p,quantities(out.y[:,-1])]
for w in [basew,.38533640413763703]:
    o,E,J,Q=solve(w)
    print('base',o,E,J,Q,'E−Q',E-Q)
    for step in (.0002,.0001):
        du=(solve(w+step)-solve(w-step))/(2*step)
        print('symmetric derivative',step,'dE/dJ',du[1]/du[2],'fixed E slope',1-E/(w*w*du[2]))
    for k,v in [('charge',J),('energy',E)]:
        for eps in (.002,.001):
            up=solve(w,1+eps,k,v);dn=solve(w,1-eps,k,v)
            print(k,eps,'delta(log w,log E,log J,log Q)/delta(log rho)',(np.log(up)-np.log(dn))/(np.log1p(eps)-np.log1p(-eps)),'positive',up,flush=True)
