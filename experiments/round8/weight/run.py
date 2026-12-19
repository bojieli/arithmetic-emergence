"""Radial fixed-charge log KG plus dynamical scalar. No third party modules."""
from pathlib import Path
import math,json
PI4=4*math.pi;Q=2*math.pi**1.5/PI4
def solve(R,n,kappa,alpha):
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
        B=[v/w for v,w in zip(b,N)]
        I=sum(v*x*x for v,x in zip(B,f));w=Q/I
        e=[.5*a[i]*(N[i]+N[i+1]) for i in range(n-1)]+[a[-1]*N[-1]]
        L=[0.]*n;J=[0.]*n;src=[0.]*n
        for i,x in enumerate(f):
            u=b[i]*N[i];d=1-2*math.log(x)
            a1=a[i-1] if i else 0.
            left=e[i-1] if i else 0.
            y=f[i+1] if i+1<n else 0.
            L[i]=left*(x-f[i-1])+e[i]*(x-y)+(u*d-w*w*B[i])*x
            J[i]=left+e[i]+u*(d-2)-w*w*B[i]
            src[i]=.5*(u*(d+1)+w*w*B[i])*x*x+N[i]*(.25*a1*(x-f[i-1])**2+(.25 if i+1<n else .5)*a[i]*(x-y)**2)
        return w,B,e,L,J,src
    def update(f,g):
        w,B,e,L,J,src=data(f,g)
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
    # y=2(1-exp(-alpha*g/2))/alpha yields canonical static gradient energy.
    y=[0.]*n;g=[0.]*n
    f=[math.exp(-.5*x*x) for x in r]
    for _ in range(6):f=update(f,g)
    for it in range(150):
        f=update(f,g)
        w,B,e,L,J,src=data(f,g)
        yy=[kappa*v for v in profile([z/(1-alpha*u/2) for z,u in zip(src,y)])]
        delta=max(abs(v-u) for v,u in zip(y,yy))
        y=yy
        g=[-2*math.log1p(-alpha*v/2)/alpha if alpha else v for v in y]
        if delta<2e-14 and it>5:break
    w,B,e,L,J,src=data(f,g)
    matter=PI4*sum(src)
    field=PI4*(sum(a[i]*(y[i+1]-y[i])**2 for i in range(n-1))+r[-1]*y[-1]**2)/(2*kappa)
    active=PI4*r[-1]*y[-1]/kappa
    residual=max(abs(v/u) for v,u in zip(L,b))
    check=abs(matter+alpha*field-active)
    assert residual<2e-8 and check<1e-9 and delta<1e-12,(residual,check,delta)
    return dict(R=R,n=n,alpha=alpha,kappa=kappa,steps=it+1,omega=w,lapse=math.exp(-g[0]),residual=residual,delta=delta,Q=PI4*w*sum(x*x*v for x,v in zip(f,B)),matter=matter,field=field,H=matter+field,active=active,ratio=active/(matter+field),identity_error=check)
if __name__=='__main__':
    rows=[]
    for R,n in [(8,100),(8,200),(8,400),(10,500)]:
        for alpha in [0,.5,1,1.5,2]:
            for k in [.01,.05,.1]:
                a=solve(R,n,k,alpha)
                rows.append(a)
                if R==10 and k==.1:print(a)
    Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
