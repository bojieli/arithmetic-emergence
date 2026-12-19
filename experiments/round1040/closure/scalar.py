from motion import *
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round996/neutral')
from forecast import interp
t=np.arange(961)
def pt(new):
    weights=np.array([1,-1.974,.991] if new else [1,-2,1])*.008
    def rhs(t,y):
        z,v,_=y
        u=np.clip(.5+(t+np.array([[z],[-z]])-np.array([240,450,660]))/120,0,1)
        f=u**3*(10+u*(-15+6*u))@weights
        g=30/120*u**2*(1-u)**2@weights
        b,dx,dt=-.5*np.array([f[0]-f[1],sum(g),g[0]-g[1]])
        return [v,-(1-v*v)*(dx+v*dt)/(1+b),(1+b)*np.sqrt(1-v*v)-1]
    return solve_ivp(rhs,[0,960],[0.,0.,0.],rtol=1e-11,atol=1e-14,max_step=.5,t_eval=t).y
def path(m,d):
    ids=np.nonzero(np.isin([-16,-8,-4,-2,-1,0,1,2,4,8,16],np.arange(-2,3)*d))[0]
    coef=np.polynomial.polynomial.polyfit(np.arange(-2,3)*d,m[:,ids].T,4)
    A=CubicSpline(t,coef.T)
    def rhs(u,y):
        z,v,_=y
        x=np.array([1,z,z*z,z**3,z**4])
        b=A(u)@x
        dx=A(u)[1:]@np.array([1.,2*z,3*z*z,4*z**3])*c
        dt=A(u,1)@x
        return [c*v,-(1-v*v)*(dx+v*dt)/(1+b),(1+b)*np.sqrt(1-v*v)-1]
    p=solve_ivp(rhs,[0,960],[0.,0.,0.],rtol=2e-10,atol=1e-14,t_eval=t,max_step=.5).y
    return np.r_[vals(p[0]/c),p[2,880:].mean()*1e6]
def field(new,sign):
    if new:return np.load('m'+str(sign)+'.npy')
    s='plus' if sign==1 else 'minus'
    return np.fromfile('../../round1003/screen/998'+s+'.dat').reshape(961,13,125).mean(2)
def measure(new):
    x,v,y=pt(new)
    print('homogeneous x450 x960 v800–960×10⁶ and mean age',vals(x),y[880:].mean()*1e6,flush=True)
    def estimate(s):
        m=field(new,s)
        scalar=interp(m[:,:11],s*x*c)
        avg=lambda r:1e6*cum(r,initial=0)[880:].mean()
        return np.r_[avg(m[:,5]),avg(scalar),avg((1+scalar)*np.sqrt(1-v*v)-1),path(m,2),path(m,4)]
    p,q=estimate(1),estimate(-1)
    print('rest scalar, matched scalar, matched age, d=2,4 point ODE x450 x960 v ppm age')
    print('plus,minus,odd,even')
    z=np.stack([p,q,.5*(p-q),.5*(p+q)])
    print(z,flush=True)
    return z
if __name__=='__main__':
    np.set_printoptions(precision=7,linewidth=180,suppress=True)
    U=measure(False);V=measure(True)
    print('change',V-U)
