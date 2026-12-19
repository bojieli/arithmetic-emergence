"""Radial fixed-charge log KG plus dynamical scalar. No third party modules."""
from pathlib import Path
import math,json
PI4=4*math.pi;alpha=.1
def solve(R,n,kappa,mode,gamma,a_exp,ginf=0.):
    scale=1.
    yinf=-2*math.expm1(-a_exp*ginf/2)/a_exp if a_exp else ginf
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
        N=[math.exp(-x) for x in g]
        G=[x**(1-gamma) for x in N]
        V=[x**(1-3*gamma) for x in N]
        B=[v*w**(-1-3*gamma) for v,w in zip(b,N)]
        I=sum(v*x*x for v,x in zip(B,f));w=Q/I
        e=[.5*a[i]*(G[i]+G[i+1]) for i in range(n-1)]+[a[-1]*G[-1]]
        L=[0.]*n;J=[0.]*n;src=[0.]*n;T=K=P=0.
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
            src[i]=(1+3*gamma)*tt+(1-gamma)*kk+(1-3*gamma)*pp
            T+=tt;K+=kk;P+=pp
        return w,B,e,L,J,src,T*PI4,K*PI4,P*PI4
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
    y=g=[0.]*n
    f=[math.exp(-.5*alpha*x*x) for x in r]
    for _ in range(6):f=update(f,g)
    for it in range(100):
        f=update(f,g)
        w,B,e,L,J,src,*_=data(f,g)
        yy=[yinf+kappa*v for v in profile([z/(1-a_exp*u/2) for z,u in zip(src,y)])]
        delta=max(abs(v-u) for v,u in zip(y,yy))
        y=yy
        g=[-2*math.log1p(-a_exp*v/2)/a_exp if a_exp else v for v in y]
        if delta<2e-14 and it>6:break
    w,B,e,L,J,src,T,K,P=data(f,g)
    matter=T+K+P
    field=PI4*(sum(a[i]*(y[i+1]-y[i])**2 for i in range(n-1))+r[-1]*(y[-1]-yinf)**2)/(2*kappa)
    H=matter+field
    if ginf:return H
    active=PI4*r[-1]*y[-1]/kappa
    virial=-3*T+K+3*P+field
    assert max(abs(v/u) for v,u in zip(L,b))<2.e-8 and delta<1.e-12
    assert min(g)>0
    # Slow translation along the x direction. Compute the regular l=1
    # departure chi from a flat-space boost by weak finite elements.
    bb=[math.exp((1+3*gamma)*v) for v in g]
    gg=[math.exp((gamma-1)*v) for v in g]
    wt=[u*x*x for u,x in zip(gg,f)]
    df=[(u-v)*x*x for u,v,x in zip(bb,gg,f)]
    # Both l=1 stiffness and source are integrated along the radial mesh.
    diag=[0.]*n;off=[0.]*(n-1);rhs=[0.]*n
    # Inner half interval: chi varies linearly from zero.
    diag[0]+=wt[0]*r[0]
    rhs[0]-=w*df[0]*r[0]**2
    for i in range(n-1):
        L0=a[i]*.5*(wt[i]+wt[i+1])
        # use edge midpoint r_e for derivative term and cellwise angular integral
        off[i]=-L0
        diag[i]+=L0+h*wt[i]
        diag[i+1]+=L0+h*wt[i+1]
        v=.5*(df[i]+df[i+1]);re=(i+1)*h
        rhs[i]+=w*v*(re**2-h*r[i])
        rhs[i+1]-=w*v*(re**2+h*r[i+1])
    src0=rhs[:]
    for i in range(1,n):
        ratio=off[i-1]/diag[i-1]
        diag[i]-=ratio*off[i-1];rhs[i]-=ratio*rhs[i-1]
    z=[0.]*n
    for i in reversed(range(n)):
        z[i]=(rhs[i]-(off[i]*z[i+1] if i<n-1 else 0))/diag[i]
    response=PI4*sum(x*y for x,y in zip(src0,z))/3
    theta=[z[i]-w*r[i] for i in range(n)]
    # Compute optimized phase contribution independently from the gradient.
    phase=PI4/3*(wt[0]*r[0]*theta[0]**2+
        sum(-off[i]*(theta[i+1]-theta[i])**2+h*(wt[i]*theta[i]**2+wt[i+1]*theta[i+1]**2) for i in range(n-1)))
    boost=PI4*w*w*sum(x*y for x,y in zip(b,df))
    motion=PI4/3*sum(.5*a[i]*(bb[i]+bb[i+1])*(f[i+1]-f[i])**2 for i in range(n-1))
    grav=PI4/(3*kappa)*sum(.5*a[i]*(bb[i]/gg[i]+bb[i+1]/gg[i+1])*(y[i+1]-y[i])**2 for i in range(n-1))
    # Harmonic exterior y=constant/r gives integral of B/G against dy.
    outer=sum(math.exp((2+2*gamma)*(-2*math.log1p(-a_exp*t/2)/a_exp if a_exp else t)) for t in [y[-1]*(i+.5)/100 for i in range(100)])/100
    grav+=PI4/(3*kappa)*r[-1]*y[-1]**2*outer
    inertia=motion+grav+phase
    decomposition=H+(motion-2*K/3)+(grav-2*field/3)+boost+response
    flat=(w0**2+alpha/2)*(math.pi/alpha)**1.5
    return dict(mode=mode,gamma=gamma,a=a_exp,kappa=kappa,n=n,R=R,H=H,active=active,virial=virial,phase=phase,motion=motion,grav=grav,phase_correction=response,inertia=inertia,positive_formula=decomposition,acceleration_ratio=active/inertia,binding_fraction=1-H/flat)
rows=[]
for mode in (0,3):
    for gamma in (-1,0,1):
        for k in (.0001,.001):
            for n in (320,640,1280):
                args=(32,n,k,mode,gamma,1-gamma)
                z=solve(*args)
                if n==1280:
                    eps=1e-5
                    z['passive']=(solve(*args,-eps)-solve(*args,eps))/(2*eps)
                    z['sensitivity']=1-z['passive']/z['H']
                    # Surface stress of a harmonic monopole plus constant external gradient.
                    radius,gradient=64.,1e-5
                    def stress(signal):
                        monopole=-k*z['active']/(PI4*radius**2)
                        gsum=0.
                        for j in range(64):
                            u=(2*j+1)/64-1
                            zgrad=monopole*u+signal
                            radial=monopole+signal*u
                            sq=monopole**2+signal**2+2*monopole*signal*u
                            gsum+=.5*sq*u-zgrad*radial
                        return gsum*PI4*radius**2/(64*k)
                    z['stress_mass']=(stress(gradient)-stress(-gradient))/(2*gradient)
                    assert abs(z['stress_mass']/z['active']-1)<1e-12
                    assert abs(z['passive']/z['active']-1)<1e-8
                    print(mode,gamma,k,z['passive']/z['active']-1,z['H'],z['inertia'],z['positive_formula'],z['acceleration_ratio'],z['phase_correction'])
                rows.append(z)

for j in range(0,len(rows),3):
    a,b,c=rows[j:j+3]
    assert abs(c['acceleration_ratio']-b['acceleration_ratio'])<.00003
    assert abs(c['positive_formula']/c['inertia']-1)<1e-5
    if c['gamma']==-1:assert abs(c['acceleration_ratio']-1)<2e-6
    else:assert c['acceleration_ratio']<.9999
    c['extrapolation']=(4*c['acceleration_ratio']-b['acceleration_ratio'])/3
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+chr(10))
