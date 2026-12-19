from analyze import *
from scipy.integrate import solve_ivp
def trajectory(triple):
    edges=[(240,1,120),(450,-2,120),(660,1,120)] if triple else [(300,1,150)]
    def rhs(t,y):
        x,v,_=y
        b=g=p=0.
        for tau,w,d in edges:
            for s in [-1,1]:
                r=min(1.,max(0.,.5+(t+s*x-tau)/d))
                amp=-.004*s*w
                b+=amp*r**3*(10+r*(-15+6*r))
                f=amp*30/d*r*r*(1-r)**2
                g+=s*f;p+=f
        return v,-(1-v*v)*(g+v*p)/(1+b),(1+b)*np.sqrt(1-v*v)-1
    T=960 if triple else 720
    a=solve_ivp(rhs,[0,T],[0,0,0],max_step=.5,rtol=1e-11,atol=1e-14,dense_output=True)
    x,v,y=a.sol(np.arange(T+1))
    return x*c,v,y
def interp(m,x,cubic=True):
    if cubic:
        z=CubicSpline(q,m,axis=1)
        # diagonal without materializing all paired distances
        j=np.clip(np.searchsorted(q,x)-1,0,len(q)-2)
        a,b,d,e=z.c[:,j,np.arange(len(x))]
        t=x-q[j]
        return ((a*t+b)*t+d)*t+e
    return np.array([np.interp(xi,q,mi) for xi,mi in zip(x,m)])
def metrics(r,x,cubic=True):
    triple=r==998
    pos,v,y=trajectory(triple)
    test=np.arange(880,961) if triple else period
    T=len(v)
    def row(comp):
        return [1e6*np.mean(comp[test]),1e6*np.polyfit(test,comp[test],1)[0],1e6*comp[test[-1]]]
    if x is None:
        print('point',r,'position450, end, vEnd, age mean slope endpoint',pos[450]/c,pos[test[-1]]/c,v[test[-1]],*row(y))
        return
    data=[]
    for j in [0,1,-1]:
        out=[]
        path=j*pos
        speed=j*v
        for a in x:
            m=interp(a.mean(2)[:,:11],path,cubic)
            scalar=cum(m,initial=0)
            rate=(1+m)*np.sqrt(1-speed**2)-1
            total=cum(rate,initial=0)
            out.append([*row(scalar),*row(total)])
        data.append(out)
    u=np.array(data)
    cols=['rest','matched','crossed']
    print('rows',r,'cubic',cubic,'columns scalar 3 and total 3, each age mean slope end')
    for k,(a,b) in enumerate([(0,0),(1,2),(2,1)]):
        A=u[a,0];B=u[b,1]
        print(cols[k],'plus',np.round(A,5),'minus',np.round(B,5))
        print(cols[k],'odd',np.round(.5*(A-B),5),'even',np.round(.5*(A+B),5))
if __name__=='__main__':
    for r in [969,990,985,998]:
        if r in [969,998]:metrics(r,None)
        files=[Path(str(r)+z+'.dat') for z in ['plus','minus']]
        if not all(a.exists() and a.stat().st_size==(961 if r==998 else 721)*13*125*8 for a in files):continue
        raw=[np.fromfile(f).reshape(-1,13,125) for f in files]
        for cubic in [True,False]:metrics(r,raw,cubic)
