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
    gradient=2*PI4/kappa*(sum(a[i]*(psi[i+1]-psi[i])**2 for i in range(n-1))+r[-1]*(psi[-1]-1)**2)
    adm=PI4*sum(src)
    lapse=PI4/2*sum(x+y for x,y in zip(src,rate))
    komar=4*T-2*V
    # radial Einstein equation at shell interfaces, in areal radius
    residual=0.
    for i in range(n-1):
        x=(i+1)*h
        P=.5*(psi[i]+psi[i+1]);D=.5*(chi[i]+chi[i+1])
        dp=(psi[i+1]-psi[i])/h;dc=(chi[i+1]-chi[i])/h
        F=.5*(f[i]+f[i+1]);dF=(f[i+1]-f[i])/h
        pr=.5*((w*P/D)**2*F*F+(dF/P**2)**2-(C+alpha-2*alpha*math.log(F))*F*F)
        areal=x*P**2
        z=1+2*x*dp/P
        gm=.5*areal*(1-z*z)
        dln=(dc/D-dp/P)/(P**2*z)
        residual=max(residual,abs(dln-(gm+kappa*areal**3*pr)/(areal**2*z*z)))
    def center(arr):
        return (150*arr[0]-25*arr[1]+3*arr[2])/128
    # Even extrapolation at 1/2,3/2 and 5/2 cell offsets.
    F0=center(f)
    N0=center(chi)/center(psi)
    local=w/N0
    predicted=C+3*alpha-2*alpha*math.log(F0)
    beta=(local**2-C+2*alpha*math.log(F0))/3
    vol=(math.pi/alpha)**1.5
    def fromrate(freq):
        amp2=math.exp((C+3*alpha-freq**2)/alpha)
        return amp2*vol*(freq**2+alpha/2)
    def trial(beta):
        # Euclidean integral of local orthonormal Gaussian stress.
        const=local**2+C+alpha-2*alpha*math.log(F0)+1.5*(alpha+beta)
        return .5*F0**2*(math.pi/beta)**1.5*const
    def integral(localrate=False,grad=False,power=0,redshift=False):
        tot=0.
        for i in range(n):
            P=psi[i];N=chi[i]/P
            potential=C+alpha-2*alpha*math.log(f[i])
            kinetic=(w/N if localrate else w)**2
            x=.5*b[i]*f[i]**2*(potential+kinetic)
            prev=.25*a[i-1]*(f[i]-f[i-1])**2 if i else 0.
            nex=(.25 if i<n-1 else .5)*a[i]*(f[i]-(f[i+1] if i<n-1 else 0))**2
            x+=(prev+nex)/(P**4 if grad else 1.)
            tot+=P**power*x*(N if redshift else 1.)
        return PI4*tot
    estimates=dict(local_peak=F0**2*vol*(predicted+alpha/2),
        local_phase=fromrate(local),remote_phase=fromrate(w),
        local_both=F0**2*vol*(local**2+alpha/2),
        local_stress=trial(alpha),local_curvature=trial(beta),
        profile_flat=integral(),profile_localrate=integral(True),
        profile_localstress=integral(True,True),
        proper=integral(True,True,6),redshifted=integral(True,True,6,True),
        komar=komar,ADM_volume=integral(True,True,5),binding_subtracted=E-gradient)
    far=2*PI4*r[-1]*(psi[-1]-1)/kappa
    return dict(mode=mode,kappa=kappa,n=n,R=R,scale=scale,peak=F0,N=N0,local=local,omega=w,
                mass=far,beta=beta,amp_rate_prediction=math.sqrt(predicted),values=estimates,
                errors={k:v/far-1 for k,v in estimates.items()},tail_residual=abs(far-adm))
def reconstruct(peak,local,mode,kappa,m=32):
    G=kappa/(4*math.pi);C=1+(mode*math.pi/6)**2
    def derivative(x,f,p,w,M):
        H=1-2*G*M/x
        kinetic=w*w*f*f
        pot=(C+alpha-alpha*math.log(max(1.e-160,f*f)))*f*f
        rho=.5*(kinetic+H*p*p+pot)
        pr=rho-pot
        nu=(G*M/x**2+kappa*x*pr)/H
        D=2*G*M/x**2-2*kappa*x*rho
        return [p,(C-alpha*math.log(max(1.e-160,f*f))-w*w)*f/H-(2/x+nu+.5*D/H)*p,-w*nu,PI4*x*x*rho]
    def add(z,y,t):return [a+t*b for a,b in zip(z,y)]
    def step(x,z,h):
        a=derivative(x,*z)
        b=derivative(x+h/2,*add(z,a,h/2))
        c=derivative(x+h/2,*add(z,b,h/2))
        d=derivative(x+h,*add(z,c,h))
        return add(z,[u+2*v+2*w+t for u,v,w,t in zip(a,b,c,d)],h/6)
    freq=local
    potential=(C+alpha-alpha*math.log(peak*peak))*peak*peak
    rho0=.5*(freq**2*peak**2+potential)
    p0=rho0-potential
    beta=(freq**2-C+alpha*math.log(peak**2))/3
    x=1/m/1024
    z=[peak*(1-.5*beta*x*x),-beta*peak*x,freq*(1-.5*kappa*(rho0/3+p0)*x*x),PI4*rho0*x**3/3]
    while x<1/m:
        z=step(x,z,x)
        x*=2
    data={}
    for i in range(1,16*m):
        z=step(i/m,z,1/m)
        if (i+1)% (2*m)==0:data[str((i+1)//m)]=z[-1]
    return data

if __name__=='__main__':
    rows=[]
    for mode in (0,1,3):
        for k in (.00001,.0001,.001):
            for scale in (.75,1.,1.25):
                for n in (320,640,1280):
                    row=solve(32,n,k,mode,scale)
                    def predict(dF=0,dw=0,m=32):
                        return reconstruct(row['peak']*(1+dF),row['local']*(1+dw),mode,k,m=m)
                    row['radial_estimate']=predict()
                    if n==1280:
                        row['finer']=predict(m=64)
                        row['offsets']=[dict(peak=df,rate=dw,estimate=predict(df,dw)['12']) for x in (1.e-6,1.e-5,1.e-4,.001) for u in (x,-x) for df,dw in ((0,u),(u,0))]
                    rows.append(row)
                if k==.001 and scale==1:print(row)
    for k in (.00001,.0001,.001):
        s=[row for row in rows if row['kappa']==k and row['n']==1280]
        print(k,{a:round(max(abs(x['errors'][a]) for x in s),8) for a in s[0]['errors']})
    fine=[x for x in rows if x['n']==1280]
    print('change',max(abs(x['finer']['12']/x['radial_estimate']['12']-1) for x in fine))
    for n in (320,640,1280):
        print('radial',n,max(abs(x['radial_estimate']['12']/x['mass']-1) for x in rows if x['n']==n))
    assert max(abs(x['radial_estimate']['12']/x['mass']-1) for x in fine)<.000031
    assert max(abs(x['errors']['komar']) for x in fine)<2e-6
    assert max(abs(x['errors']['ADM_volume']) for x in rows)<1e-9
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+chr(10))
