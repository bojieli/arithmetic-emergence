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
    return dict(R=R,n=n,mode=mode,kappa=kappa,steps=it+1,omega=w,Q=Q*PI4,lapse=chi[0]/psi[0],flat=E0,ADM=adm,lapse_mass=lapse,Komar=komar,proper_energy=E,field_binding=gradient,initial=initial,linear_binding_coeff=pred,static_binding=(E0-adm)/kappa,initial_binding=(E0-initial)/kappa,radial_residual=residual,poisson=diff,field_residual=max(abs(x/y) for x,y in zip(L,b)))
if __name__=='__main__':
    rows=[]
    for j in (0,3):
        A=1+(math.pi*j/6)**2+3.5*alpha
        leading=(math.pi/alpha)**3*math.sqrt(math.pi*alpha/2)/(4*math.pi**2)*(A*A+A*alpha/2-9*alpha**2/16)
        print(j,leading)
        for k in (1e-5,2e-5,1e-4,1e-3):
            for n in (320,640,1280):
                z=solve(32,n,k,j)
                z['analytic']=leading
                assert abs(z['ADM']+z['field_binding']-z['proper_energy'])<1.e-8
                assert z['poisson']<1e-12 and z['field_residual']<1e-9
                if n==1280 and k==1e-3:
                    t,u=[solve(32,n,k,j,1+step) for step in (1e-4,-1e-4)]
                    z['frequency_dH']=(t['ADM']-u['ADM'])/(t['Q']-u['Q'])
                    print(z)
                    assert abs(z['frequency_dH']/z['omega']-1)<1e-7
                rows.append(z)
                print(j,k,n,*[round(z[t],9) for t in ['ADM','lapse_mass','Komar','initial','linear_binding_coeff','static_binding','initial_binding','radial_residual']])
    for i in (0,12):
        def refine(z,k):
            return (4*rows[z+2][k]-rows[z+1][k])/3
        for key in ('static_binding','initial_binding'):
            estimate=2*refine(i,key)-refine(i+3,key)
            print('leading',key,estimate,rows[i]['analytic'])
            assert abs(estimate/rows[i]['analytic']-1)<1e-5
        for j in range(i,i+12,3):
            assert abs(refine(j,'ADM')-refine(j,'Komar'))<1e-6
            assert abs(rows[j]['ADM']-rows[j]['Komar'])>15*abs(rows[j+2]['ADM']-rows[j+2]['Komar'])
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+chr(10))