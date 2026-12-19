"""Radial fixed-charge log KG plus dynamical scalar. No third party modules."""
from pathlib import Path
import math,json
PI4=4*math.pi;alpha=.1
def solve(R,n,kappa,mode,ginf=0.):
    scale=1.
    C=1+(math.pi*mode/6)**2
    w0=math.sqrt(C+3*alpha)
    Q=w0*(math.pi/alpha)**1.5/PI4*scale
    h=R/n
    r=[(i+.5)*h for i in range(n)]
    b=[h*(t*t+h*h/12) for t in r]
    a=[h*(i+1)**2 for i in range(n)]
    def profile(src):
        mass=[];acc=0
        for s in src:acc+=s;mass.append(acc)
        u=[0.]*n;u[-1]=acc/r[-1]
        for i in reversed(range(n-1)):u[i]=u[i+1]+mass[i]/a[i]
        return u
    def data(f,g):
        N=[(1-x/2)/(1+x/2) for x in g]
        G=[1-x*x/4 for x in g]
        V=[x*(1+y/2)**6 for x,y in zip(N,g)]
        B=[v*(1+z/2)**6/w for v,w,z in zip(b,N,g)]
        I=sum(v*x*x for v,x in zip(B,f));w=Q/I
        e=[.5*a[i]*(G[i]+G[i+1]) for i in range(n-1)]+[a[-1]*G[-1]]
        L=[0.]*n;J=[0.]*n;src=[0.]*n;T=K=P=0.
        corr=0.
        for i,x in enumerate(f):
            u=b[i]*V[i];d=C-2*alpha*math.log(x)
            a1=a[i-1] if i else 0.
            left=e[i-1] if i else 0.
            y=f[i+1] if i+1<n else 0.
            L[i]=left*(x-f[i-1])+e[i]*(x-y)+(u*d-w*w*B[i])*x
            J[i]=left+e[i]+u*(d-2*alpha)-w*w*B[i]
            tt=.5*w*w*B[i]*x*x
            pp=.5*u*(d+alpha)*x*x
            kk=G[i]*(.25*a1*(x-f[i-1])**2+(.25 if i+1<n else .5)*a[i]*(x-y)**2)
            q=.5*g[i]
            src[i]=(tt+kk+pp)/(1-q*q)+(3*tt-kk-3*pp)/(1+q)
            corr+=q*q*(tt+kk+pp)/(1-q*q)-q*(3*tt-kk-3*pp)/(1+q)
            T+=tt;K+=kk;P+=pp
        return w,B,e,L,J,src,T*PI4,K*PI4,P*PI4,corr*PI4
    def update(f,g):
        w,B,e,L,J,src,*_=data(f,g)
        t=[f[i]*B[i] for i in range(n)]
        y=t.copy();x=[-u for u in L]
        # Solve tridiagonal block for Newton RHS and rank-one vector.
        for i in range(1,n):
            c=e[i-1]/J[i-1]
            J[i]-=c*e[i-1];x[i]+=c*x[i-1];y[i]+=c*y[i-1]
        x[-1]/=J[-1];y[-1]/=J[-1]
        for i in reversed(range(n-1)):
            x[i]=(x[i]+e[i]*x[i+1])/J[i];y[i]=(y[i]+e[i]*y[i+1])/J[i]
        coef=4*w**3/Q
        D=coef*sum(z*u for z,u in zip(t,x))/(1+coef*sum(z*u for z,u in zip(t,y)))
        dx=[u-D*v for u,v in zip(x,y)]
        step=min([1]+[-.7*f[i]/z for i,z in enumerate(dx) if z<0 and f[i]>1e-13])
        return [max(1e-80,u+step*v) for u,v in zip(f,dx)]
    g=[0.]*n
    f=[math.exp(-.5*alpha*x*x) for x in r]
    for _ in range(6):f=update(f,g)
    for it in range(100):
        f=update(f,g)
        w,B,e,L,J,src,*_=data(f,g)
        gg=[ginf+kappa*v for v in profile(src)]
        delta=max(abs(v-u) for v,u in zip(g,gg))
        g=gg
        if delta<2e-14 and it>6:break
    w,B,e,L,J,src,T,K,P,corr=data(f,g)
    field=PI4*(sum(a[i]*(g[i+1]-g[i])**2 for i in range(n-1))+r[-1]*(g[-1]-ginf)**2)/(2*kappa)
    active=PI4*r[-1]*(g[-1]-ginf)/kappa
    H=T+K+P+field
    virial=-3*T+K+3*P+field
    residual=max(abs(v/u) for v,u in zip(L,b))
    assert abs(active-H+virial-corr)<1e-9 and residual<1.e-9 and delta<1e-12
    return dict(mode=mode,kappa=kappa,n=n,H=H,active=active,ratio=active/H,virial=virial,corrected_gap=corr,field=field,omega=w,N=(1-.5*g[0])/(1+.5*g[0]))
import math as m
def ray(kind,mu,count=512):
    # mu=GM/b. Set b=1.
    if kind=='gr':
        # Independent Schwarzschild areal-coordinate integral,
        # with u=b/s, root of 1-u²+2mu u³=0.
        root=1.
        for _ in range(12):
            root-=(1-root*root+2*mu*root**3)/(-2*root+6*mu*root**2)
        def integrand(i):
            x=1-((i+.5)/count)**2
            return 2/m.sqrt((1+x)-2*mu*root*(1+x+x*x))
        return 2*m.fsum(integrand(i) for i in range(count))/count-m.pi
    def index(q):
        if kind=='exp':return m.exp(2*q)
        return (1+q/2)**2/((1-q/2)/(1+q/2))
    root=mu
    for _ in range(100):root=mu*index(root)
    # Integration variable x=1−(rmin/r), with quadratic endpoint transform.
    def f(i):
        t=(i+.5)/count
        x=1-t*t
        dl=2*m.log(index(root*x)/index(root))
        return 2*t/m.sqrt(t*t*(2-t*t)+m.expm1(dl))
    return 2*m.fsum(f(i) for i in range(count))/count-m.pi
def checkorbit(q):
    # Set GM=1.
    r=1/q
    p=1+q/2
    s=r*p*p
    N=(1-q/2)/p
    dN=q*q/(p*p)
    ds=p*(1-q/2)
    omega=m.sqrt(N*dN/(s*ds))
    assert abs(N-m.sqrt(1-2/s))<1e-14 and abs(omega*s**1.5-1)<1e-14
    return dict(q=q,s=s,N=N,omega=omega)
def waves(h):
    # Linear Riemann from h_00=h_ii=2y, plane wave along z.
    def y(t,x,y,z):return m.cos(t-z)
    base=y(0,0,0,0)
    def dd(i):
        plus=[0.]*4;plus[i]=h
        minus=[0.]*4;minus[i]=-h
        return (y(*plus)+y(*minus)-2*base)/(h*h)
    tide=[-dd(j)-dd(0) for j in (1,2,3)]
    return dict(h=h,E=tide,error=max(abs(u-v) for u,v in zip(tide,[1,1,2])))
rows=[]
for mode in (0,3):
    A=1+(m.pi*mode/6)**2+3.5*alpha
    pred=-(m.pi/alpha)**3*m.sqrt(m.pi*alpha/2)/(4*m.pi**2)*(A*alpha/2+3*alpha**2/8)
    for kappa in (.000005,.00001,.0001,.001):
        for n in (320,640,1280):
            row=solve(32,n,kappa,mode)
            row['gap_per_k']=row['corrected_gap']/kappa
            row['leading_prediction']=pred
            if n==1280 and kappa==.001:
                eps=1e-5
                row['passive']=(solve(32,n,kappa,mode,-eps)['H']-solve(32,n,kappa,mode,eps)['H'])/(2*eps)
                assert abs(row['passive']/row['active']-1)<1e-8
            rows.append(row)
        print(mode,kappa,pred,row['gap_per_k'],row['H'],row['active'],row['ratio'],row['virial'])
    def refine(i):return (4*rows[i]['gap_per_k']-rows[i-1]['gap_per_k'])/3
    extrap=2*refine(-10)-refine(-7)
    print('extrap',extrap)
    assert abs(extrap/pred-1)<1.e-5
rays=[]
for mu in (.005,.02,.05,.1,.15):
    rec=dict(mu=mu)
    for kind in ('gr','scalar','exp'):
        z,t=ray(kind,mu,512),ray(kind,mu,1024)
        rec[kind]=(4*t-z)/3
    assert abs(rec['gr']-rec['scalar'])<1e-8
    rays.append(rec)
    print(rec)
out=dict(solutions=rows,rays=rays,orbits=[checkorbit(q) for q in (.001,.01,.05,.1,.15)],waves=[waves(h) for h in (.1,.05,.025,.0125)])
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
