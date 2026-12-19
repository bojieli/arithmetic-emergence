from cell import *
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
A=c*.8879636367810232
def check(h,b):
    v0,alpha,*_=cell(h)
    zmax=4*b
    # lookup as function of scaled deficit, to control interpolation error
    grid=np.linspace(-.05,1.1,16)
    v=CubicSpline(grid,[cell(h,1-A*u/b)[0]/v0 for u in grid])
    def shoot(p):
        # independent variable Z = c*z/v0. p is dimensionless transverse slowness
        def rhs(Z,y):
            x,p,delta=y
            r=np.hypot(x,Z)
            u=b/r
            q=v(u)
            qx=-v(u,1)*u*x/r**2
            f=np.sqrt(1-p*p)
            return p/(q*f),-f*qx/q**2,(1/(q*f)-1)/c
        return solve_ivp(rhs,[-zmax,zmax],[b,p,0.],method='DOP853',rtol=2e-12,atol=[1e-10,1e-16,1e-13],max_step=b/25).y[:,-1]
    p=brentq(lambda p:shoot(p)[0]-b,-.0001,.0001,xtol=1e-16)
    x,pout,dt=shoot(p)
    ang=(np.arcsin(p)-np.arcsin(pout))
    ratio=zmax/b
    expected=2*alpha*A/b*ratio/np.hypot(1,ratio)
    delay=2*alpha*A/c*np.arcsinh(ratio)
    print(h,b,alpha,ang,expected,dt,delay,x-b)
print('h b alpha angle predictedAngle delay predictedDelay endpointError')
for h in [0,.002,.01,.02,.04,.08]:
    for b in [1000,5000]:check(h,b)
