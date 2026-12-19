"""Dimensionless unit O(4) hedgehog, variational and boosted-slice diagnostics."""
import math as m, json, tempfile, subprocess, os
from pathlib import Path
pi=m.pi
def solve(R,n,mu,k=1):
    N=R*n;h=1/n
    f=[pi*(1-i*h/m.sqrt(i*i*h*h+2.5*k/(1+mu))) for i in range(N+1)]
    f[-1]=0.
    def evaluate(f,full=True):
        e2=[];e4=[]
        if full:g=[0.]*(N+1);d=[0.]*(N+1);a=[0.]*N
        for i in range(N):
            r=(i+.5)*h;u=(f[i+1]-f[i])*n;t=(f[i+1]+f[i])*.5
            x=m.sin(t)**2;y=u*u;r2=r*r
            e2.append(.5*r2*y+x+2*mu*mu*r2*m.sin(.5*t)**2);e4.append(k*x*(y+.5*x/r2))
            if full:
                s=m.sin(2*t);b=.5*r2+k*x
                p=.5*h*(s*(1+k*(y+x/r2))+mu*mu*r2*m.sin(t))
                g[i]+=p-2*b*u; g[i+1]+=p+2*b*u
                z=.25*h*(2*m.cos(2*t)*(1+k*(y+x/r2))+k*s*s/r2+mu*mu*r2*m.cos(t))
                d[i]+=z-2*k*s*u+2*b*n
                d[i+1]+=z+2*k*s*u+2*b*n
                a[i]=z-2*b*n
        E=m.fsum(e2)*h;F=m.fsum(e4)*h
        if full:return E,F,g,d,a
        return E+F
    for it in range(30):
        E,F,g,d,a=evaluate(f)
        pivots=[]
        for i in range(1,N):
            if i>1:
                q=a[i-1]/d[i-1];d[i]-=q*a[i-1];g[i]-=q*g[i-1]
            if d[i]<=0:raise ValueError((R,n,i,it,d[i]))
            pivots.append(d[i])
        step=[0.]*(N+1)
        for i in range(N-1,0,-1):step[i]=(-g[i]-a[i]*step[i+1])/d[i]
        scale=1
        if max(map(abs,step))<1e-12:break
        while scale>1e-6:
            cand=[x+scale*y for x,y in zip(f,step)]
            if evaluate(cand,False)<=E+F+1e-14:break
            scale*=.5
        assert scale>1e-6
        f=cand
    else:raise ValueError('no convergence')
    E,F,g,d,a=evaluate(f)
    M=[h*((i*h)**2+2*m.sin(t)**2) for i,t in enumerate(f)]
    def shifted(l,vector=None):
        u=[0.]*(N+1);z=[0.]*(N+1)
        for i in range(1,N):
            q=a[i-1]/u[i-1] if i>1 else 0
            u[i]=d[i]-l*M[i]-q*a[i-1]
            if u[i]<=0:return False
            if vector is not None:z[i]=M[i]*vector[i]-q*z[i-1]
        if vector is None:return True
        for i in range(N-1,0,-1):z[i]=(z[i]-a[i]*z[i+1])/u[i]
        return z
    lo,hi=0,mu*mu+10
    assert shifted(lo) and not shifted(hi)
    for _ in range(54):
        mid=.5*(lo+hi)
        if shifted(mid):lo=mid
        else:hi=mid
    w=m.sqrt(lo)
    v=[1.]*(N+1)
    for _ in range(3):
        z=shifted(lo-1e-7,v)
        mx=max(z); v=[x/mx for x in z]
    q=[x*y*y for x,y in zip(M,v)]
    residual=max(abs((d[i]-lo*M[i])*v[i]+a[i-1]*v[i-1]+a[i]*v[i+1]) for i in range(1,N))
    r=dict(R=R,n=n,mu=mu,mass=4*pi*(E+F),w=w,frequency_gap=mu-w,fraction_inside_2=sum(q[:2*n+1])/sum(q),fraction_inside_4=sum(q[:4*n+1])/sum(q),rms_radius=m.sqrt(sum((i*h)**2*x for i,x in enumerate(q))/sum(q)),mode_residual=residual,max_gradient=max(map(abs,g[1:-1])),iterations=it)
    print(mu,R,n,w,r['fraction_inside_2'],r['rms_radius'],r['mass'])
    return r,f,v
