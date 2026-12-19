"""Static Einstein and rotating logarithmic scalar. No third party modules."""
from pathlib import Path
import math,json
PI4=4*math.pi;alpha=.1
def solve(R,n,kappa,mode,scale=1.):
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
        psi,chi=g

        G=[p*c for p,c in zip(psi,chi)]
        V=[p**5*c for p,c in zip(psi,chi)]
        B=[v*p**7/c for v,p,c in zip(b,psi,chi)]
        I=sum(v*x*x for v,x in zip(B,f));w=Q/I
        e=[.5*a[i]*(G[i]+G[i+1]) for i in range(n-1)]+[a[-1]*G[-1]]
        L=[0.]*n;J=[0.]*n;src=[];rate=[];proper=0.;T=K=P=0.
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
            src.append((tt+kk+pp)/chi[i])
            rate.append((7*tt-kk-5*pp)/psi[i])
            proper+=src[-1]*psi[i]
            T+=tt;K+=kk;P+=pp
        return w,B,e,L,J,src,rate,T*PI4,K*PI4,P*PI4,proper*PI4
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
    flat=[1.]*n
    f=[math.exp(-alpha*x*x/2) for x in r]
    for _ in range(8):f=update(f,(flat,flat))
    _,_,_,_,_,base,rate0,*_=data(f,(flat,flat))
    E0=PI4*sum(base)
    pred=.5*PI4*sum(x*y for x,y in zip(rate0,profile(base)))
    # Alternative time-symmetric geometry, with the original coordinate field
    # and densitized momentum unchanged. Solve the Hamiltonian constraint only.
    source=base.copy()
    for _ in range(80):
        p=[1+.5*kappa*x for x in profile(source)]
        new=data(f,(p,[t**7 for t in p]))[5] # B = 1 everywhere
        if max(abs(x-y) for x,y in zip(new,source))<1e-14:break
        source=new
    initial=PI4*sum(new)
    psi,chi=flat,flat
    for it in range(150):
        f=update(f,(psi,chi))
        w,B,e,L,J,src,rate,T,K,V,E=data(f,(psi,chi))
        p=[1+.5*kappa*x for x in profile(src)]
        c=[1-.5*kappa*x for x in profile(rate)]
        diff=max(max(abs(x-y) for x,y in zip(p,psi)),max(abs(x-y) for x,y in zip(c,chi)))
        psi,chi=p,c
        if diff<4e-14 and it>6:break
    w,B,e,L,J,src,rate,T,K,V,E=data(f,(psi,chi))
    return psi,chi,f,PI4*sum(src),w
def optical(b,refraction,n):
    # Isotropic radius r=r0/cos(theta)
    r0=b
    for _ in range(14):
        n0=refraction(r0)[0]
        r0=b/n0
    n0,dn=refraction(r0)
    assert abs(n0*r0/b-1)<2e-13
    def func(i):
        if i==0:return 1/math.sqrt(1+r0*dn/n0)-1
        theta=math.pi*i/(2*n)
        z=refraction(r0/math.cos(theta))[0]
        h=(z-n0)*(z+n0)/(n0*n0*math.sin(theta)**2)
        assert h>-.8
        return math.expm1(-.5*math.log1p(h))
    return math.pi*math.fsum((1 if i in (0,n) else 4 if i%2 else 2)*func(i) for i in range(n+1))/(3*n),r0
def exterior(m):
    def f(r):
        q=.5*m/r
        j=(1+q)**3/(1-q)
        return j,-j*q*(3/(1+q)+1/(1-q))/r
    return f
def measure(j,k,n,order=512):
    psi,chi,f,M,w=solve(32,n,k,j)
    G=k/PI4
    h=32/n
    def cubic(y,r):
        t=r/h-.5
        i=int(t);z=t-i
        if i>=n-1:
            return 1+(y[-1]-1)*(32-.5*h)/r,-(y[-1]-1)*(32-.5*h)/r**2
        assert i>=1
        d0=.5*(y[i+1]-y[i-1])
        d1=.5*(y[i+1]-y[i-1]) if i==n-2 else .5*(y[i+2]-y[i])
        if i==n-2:
            d1=-(y[-1]-1)*h/(32-.5*h)
        v=y[i+1]-y[i]
        c=3*v-2*d0-d1;d=d1+d0-2*v
        return y[i]+z*(d0+z*(c+z*d)),(d0+z*(2*c+3*z*d))/h
    def index(r):
        p,dp=cubic(psi,r);c,dc=cubic(chi,r)
        u=p**3/c
        return u,u*(3*dp/p-dc/c)
    def orbit(s):
        r=s
        for _ in range(14):r=s/cubic(psi,r)[0]**2
        p,dp=cubic(psi,r);c,dc=cubic(chi,r)
        assert abs(s-r*p*p)<1.e-12
        N=c/p
        v2=(dc/c-dp/p)*r/(1+2*r*dp/p)
        assert 0<v2<1
        return dict(s=s,r=r,N=N,redshift=1/N-1,v=math.sqrt(v2),Omega=N*math.sqrt(v2)/s,
                   M_orb=N*N*v2*s/G,M_z=(1-N*N)*s/(2*G),M_enc=s*(1-(1+2*r*dp/p)**2)/(2*G))
    cal=orbit(16)['M_orb']
    data=[]
    for s in (1,2,3,4,6,8,12,16,20,24,28):
        z=orbit(s)
        z['N_pred']=math.sqrt(1-2*G*cal/s)
        z['Omega_pred']=math.sqrt(G*cal/s**3)
        angle,r0=optical(s,index,order)
        pred=optical(s,exterior(G*cal),256)[0]
        mu=angle*s/4.
        for _ in range(8):mu*=angle/optical(s,exterior(mu),128)[0]
        assert abs(optical(s,exterior(mu),128)[0]/angle-1)<1e-8
        z.update(b=s,alpha=angle,closest=r0,alpha_pred=pred,M_ray=mu/G,M_leading=angle*s/(4*G),weak_gaussian=4*G*(1+(math.pi*j/6)**2+.35)*(math.pi/.1)**1.5/s*(1-math.exp(-.1*s*s)))
        data.append(z)
    return dict(j=j,k=k,n=n,order=order,M=M,M_cal=cal,omega=w,N_central=chi[0]/psi[0],probes=data)
if __name__=='__main__':
    rows=[]
    for j in (0,3):
        for k in (1.e-5,.001):
            for n,order in ((320,512),(640,512),(1280,512),(1280,1024)):
                row=measure(j,k,n,order)
                rows.append(row)
            print(j,k,row['M'],row['M_cal'])
            print('quadrature',max(abs(x['alpha']/y['alpha']-1) for x,y in zip(rows[-2]['probes'],row['probes'])))
            print('outer',max(abs(x[key]/row['M_cal']-1) for x in row['probes'] if x['s']>=12 for key in ('M_z','M_orb','M_ray')))
            if k==.001:
                for x in row['probes']:print(x['s'],*[round(x[key],8) for key in ('redshift','v','M_enc','M_z','M_orb','M_ray','alpha','alpha_pred')])
            assert max(abs(x['alpha']/y['alpha']-1) for x,y in zip(rows[-2]['probes'],row['probes']))<3e-8
            assert max(abs(x[key]/row['M_cal']-1) for x in row['probes'] if x['s'] in (12,20,24,28) for key in ('M_z','M_orb','M_ray'))<3.1e-6
            assert max(abs(x['alpha']/y['alpha']-1) for x,y in zip(rows[-3]['probes'],rows[-2]['probes']))<.0002
            assert abs(row['M']/row['M_cal']-1)<2e-6
            if k<.0001:assert max(abs(x['alpha']/x['weak_gaussian']-1) for x in row['probes'])<.0021
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+chr(10))
