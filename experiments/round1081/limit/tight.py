from compare import *
from scipy.special import roots_legendre
def trial(w,x,order=8):
    # Quadratic interpolation on unit intervals. Choose midpoint acceleration so E-L residual vanishes there.
    t=w.times
    v=np.diff(x)
    g=1/np.sqrt(1-v*v)
    def df(r):
        y=0
        for l,_,a in w.knots:
            s=np.clip((r-l)/w.d,0,1)
            y+=a*30/w.d*(s*(1-s))**2
        return y
    def field(t,x):
        b=.5*w.e*(w.F(t-x)-w.F(t+x))
        p=.5*w.e*df(t-x)
        q=.5*w.e*df(t+x)
        return b,-p-q,p-q
    a=np.zeros_like(v)
    for _ in range(5):
        b,bx,bt=field(t[:-1]+.5,x[:-1]+v/2-a/8)
        a=-(bx+v*bt)/(g*g*(1+b))
    b,bx,bt=field(t[:-1]+.5,x[:-1]+v/2-a/8)
    midpoint=np.abs((bx+v*bt)*g+(1+b)*a*g**3)
    assert midpoint.max()<1.e-15
    V=np.abs(v)+np.abs(a)/2
    G=1/np.sqrt(1-V*V)
    H=w.e*3.75/w.d;J=w.e*2*5.774/w.d**2
    lam=1-w.e-J/np.pi**2-2*H*V*G/np.pi
    assert min(lam)>.99 and max(V)<.06
    # |dR/dt| for R=γ(bx+v bt)+γ³(1+b)a.
    L=G*(J*(1+V)**2+H*np.abs(a))+G**3*H*np.abs(a)*(1+V)**2+3*(1+w.e)*V*G**5*a*a
    remaining=(midpoint+L/2)**2/(24*lam)
    # Split at every F knot crossing. On each piece b is a polynomial of degree at most ten.
    midx=x[:-1]+v/2-a/8
    cuts=[np.zeros_like(v),np.ones_like(v)]
    for sign in [1,-1]:
        for left,right,weight in w.knots:
            for k in [left,right]:
                d=k-t[:-1]-sign*x[:-1]
                z=np.clip(d,0,1)
                for _ in range(4):
                    r=z*(1+sign*(v+.5*a*(z-1)))-d
                    z=np.clip(z-r/(1+sign*(v+a*(z-.5))),0,1)
                if np.any((z>0)&(z<1)):cuts.append(z)
    cuts=np.sort(np.stack(cuts),axis=0)
    A=0
    p,q=roots_legendre(order)
    for y0,y1 in zip(cuts,cuts[1:]):
        s=(y0+y1+p[:,None]*(y1-y0))/2
        X=x[:-1]+s*(v+.5*a*(s-1))
        T=t[:-1]+s
        b=w.e*.5*(w.F(T-X)-w.F(T+X))
        A+=(y1-y0)*.5*(q@((1+b)*np.sqrt(1-(v+a*(s-.5))**2)))
    return A,remaining
def compare(label,w,x,u):
    A,R=trial(w,x,12)
    B,_=trial(w,x,20)
    S=np.r_[0.,np.cumsum(A-1+R)]*1e6
    correct=u@[1,.046]-S
    h=correct-np.minimum.accumulate(correct)
    best=max(h.max()/2,max(correct))
    print(label,'cost gap μtime, GL12 vs20, 1st and 2nd tight mean gains, .046 sup change',np.round([R.sum()*1e6,sum(abs(A-B))*1e6,S[450],S[880:].mean()-S[450],best],8))
if __name__=='__main__':
    np.set_printoptions(linewidth=200,suppress=True)
    for case in cases():compare(*case)
