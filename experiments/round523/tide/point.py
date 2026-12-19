import inertial
from inertial import *
def paths(D,Q,step=.2):
    ts=np.arange(0,1100+step*.1,step)
    N=len(ts)
    grid=np.zeros((N,2,3))
    q=np.array([Q,B])
    def acc(t,x,u):
        s=np.full(2,t-D)
        for _ in range(7):
            z=np.maximum(s,0.)/step
            j=z.astype(int)
            b=z-j
            m=np.arange(1,-1,-1)
            p=grid[j,m]*(1-b[:,None])+grid[j+1,m]*b[:,None]
            p[s<0]=0
            y,v,a=p.T
            R=D-y-x
            s=t-R
        f=-q/R*np.sqrt((1+v)/(1-v))
        return -(1-u*u)*f/(1+f)/(1-v)*((1+u)*a/(1-v*v)+(1+u*v)/R)
    for n,t in enumerate(ts):
        x,v,_=grid[n].T
        a=acc(t,x,v)
        grid[n,:,2]=a
        if n==N-1:break
        xn=x+step*v+.5*step*step*a
        vn=v+.5*step*(a+acc(t+step,xn,v+step*a))
        grid[n+1,:,0]=xn;grid[n+1,:,1]=vn
    return ts,grid
@lru_cache(None)
def point(D,Q):
    ts,g=paths(D,Q)
    path=-g[:,1,:2].copy()
    path[:,0]+=D
    return CubicSpline(ts,path)
if __name__=='__main__':
    inertial.orbit=point
    for D,tag in [(220,'a'),(300,'d'),(220,'c')]:
        run(D,tag,9,prefix="point")
