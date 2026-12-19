import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
r=np.array([1,4,6,9,11,14,16])
w=np.array([73920,13860,-9240,-2464,2016,264,-231])
m=w[r%2==1].sum()/625000
def force(x,h):
    pair=lambda f,j:2*f-np.roll(f,j)-np.roll(f,-j)
    G=(16*pair(x,5)-pair(x,10))/(300*h*h)
    M=sum(c*pair(x*x,j) for j,c in zip(r,w))/625000
    return -G-.5*x*M
def test(h):
    l1=64/(300*h*h);l2=28/(300*h*h)
    for a in (.12,.9,2.9):
        for s,l,k in [(np.array([1.,-1.]),l1,0.),(np.array([1.,0.,-1.,0.]),l2,m)]:
            err=np.max(abs(force(a*s,h)+(l*a+k*a**3)*s))
            assert err<1.e-11
    # Crossing 0 to amplitude/2 versus 0 to full amplitude
    for strength in (.1,1,3,10):
        f=lambda t:(l2+m*strength**2*(1+np.sin(t)**2)/2)**-.5
        D=quad(f,0,np.pi/2)[0]
        frac=quad(f,0,np.pi/6)[0]/D
        print('periodic',h,strength,'T2',2*np.pi/l1**.5,'T4',4*D,'frac2',1/3,'frac4',frac,'difference',frac-1/3)
    # Monotone first descent of period 2 to 1, vs equal endpoint affine solution
    for eps in (.001,.00001):
        # rescale deviations by eps
        def fun(t,y):
            u,v,du,dv=y
            F=(32*(u-v)/(300*h*h))
            K=2*m*(u-v)*(2+eps*(u+v))
            return [du,dv,-F-.5*(1+eps*u)*K,F+.5*(1+eps*v)*K]
        sol=solve_ivp(fun,[0,10],[1.,-1.,0.,0.],rtol=1e-12,atol=1.e-13,dense_output=True,max_step=.01)
        def hit(level):
            j=np.flatnonzero(sol.y[0]<level)[0]
            return brentq(lambda t:sol.sol(t)[0]-level,sol.t[j-1],sol.t[j])
        t1,t2,t3=[hit(q) for q in [.98,.49,0.]]
        assert np.all(sol.sol(np.linspace(t1,t3,101))[2]<0)
        print('positive',h,eps,t1,t2,t3,'fraction',(t2-t1)/(t3-t1),'affine',.5)
for h in (.25,1.):test(h)
