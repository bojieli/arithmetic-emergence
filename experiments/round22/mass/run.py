"""Radial fixed-charge log KG plus dynamical scalar. No third party modules."""
from pathlib import Path
import math,json
PI4=4*math.pi;alpha=.1
def solve(R,n,kappa,mode,gamma,a_exp,scale=1.):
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
        yy=[kappa*v for v in profile([z/(1-a_exp*u/2) for z,u in zip(src,y)])]
        delta=max(abs(v-u) for v,u in zip(y,yy))
        y=yy
        g=[-2*math.log1p(-a_exp*v/2)/a_exp if a_exp else v for v in y]
        if delta<2e-14 and it>6:break
    w,B,e,L,J,src,T,K,P=data(f,g)
    matter=T+K+P
    field=PI4*(sum(a[i]*(y[i+1]-y[i])**2 for i in range(n-1))+r[-1]*y[-1]**2)/(2*kappa)
    active=PI4*r[-1]*y[-1]/kappa
    residual=max(abs(v/u) for v,u in zip(L,b))
    H=matter+field
    virial=-3*T+K+3*P+field
    discrepancy=active-(matter+(gamma+a_exp)*field)
    check=abs(discrepancy+gamma*virial)
    assert residual<2e-8 and check<1e-8 and delta<1e-12,(residual,check,delta)
    return dict(R=R,n=n,gamma=gamma,a_exp=a_exp,kappa=kappa,mode=mode,steps=it+1,omega=w,lapse=math.exp(-g[0]),residual=residual,delta=delta,Q=PI4*Q,T=T,K=K,P=P,matter=matter,field=field,H=H,active=active,ratio=active/H,virial=virial,identity_error=check,continuum_error=discrepancy)
def bending(gamma,aa,m,n):
    # impact parameter one, u=b/r, m=κ active/(4πb).
    def lnindex(z):
        return (1+gamma)*(-2*math.log1p(-aa*z/2)/aa if aa else z)
    z=m
    for _ in range(20):z=m*math.exp(lnindex(z))
    slope=z*(1+gamma)/(1-aa*z/2)
    def integrand(t):
        if not t:return 2/math.sqrt(2-2*slope)
        dl=-(1+gamma)*(2*math.log1p(aa*z*t*t/(2-aa*z))/aa if aa else z*t*t)
        return 2*t/math.sqrt(t*t*(2-t*t)+math.expm1(2*dl))
    return 2*math.fsum((1 if i in (0,n) else 4 if i%2 else 2)*integrand(i/n) for i in range(n+1))/(3*n)-math.pi
if __name__=='__main__':
    rows=[]
    for mode in (0,3):
        for gamma,aa in ((-1,2),(0,1),(1,0),(0,0),(1,1)):
            for n in (160,320,640,1280):
                row=solve(32,n,.001,mode,gamma,aa)
                rows.append(row)
            print(mode,gamma,aa,row['ratio'],row['field'],row['H'],row['virial'],row['continuum_error'])
    for i in range(0,len(rows),4):
        r=rows[i:i+4]
        vals=[abs(z['virial']) for z in r]
        assert all(3.9<a/b<4.1 for a,b in zip(vals,vals[1:]))
        z=r[-1]
        if z['gamma']+z['a_exp']==1:
            assert abs(z['ratio']-1)<2e-6
            plus,minus=[solve(32,1280,.001,z['mode'],z['gamma'],z['a_exp'],scale=1+s*1e-4) for s in (1,-1)]
            z['energy_derivative']=(plus['H']-minus['H'])/(plus['Q']-minus['Q'])
            assert abs(z['energy_derivative']/z['omega']-1)<1e-8
    rays=[]
    for gamma in (-1,0,1):
        for m in (.001,.0001,.00001):
            aa=1-gamma
            y=bending(gamma,aa,m,4096)
            error=abs(y-bending(gamma,aa,m,2048))
            sec=(y-2*(1+gamma)*m)/m**2
            pred=math.pi*((1+gamma)**2+(1+gamma)*aa/4)
            assert error<1e-12
            if m==1e-5:assert abs(sec-pred)<.001
            rays.append(dict(gamma=gamma,aa=aa,m=m,angle=y,normalized=y/(4*m),grid_change=error,second=sec,predicted_second=pred))
            print(gamma,m,y,y/(4*m),sec,pred)
    rows=dict(solutions=rows,rays=rays)
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+chr(10))
