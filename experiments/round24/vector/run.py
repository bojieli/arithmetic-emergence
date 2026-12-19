"""Weak-vector audit, uniformly translating Gaussian sources. Python stdlib."""
from math import pi,sqrt,exp,fsum
from pathlib import Path
import json
alpha=.1
def grid(a,b,n):
    h=(b-a)/n
    return [(a+i*h,h*(1 if i in (0,n) else 4 if i%2 else 2)/3) for i in range(n+1)]
def moments(j):
    A=1+(pi*j/6)**2+3.5*alpha
    P=A*A-A*alpha/3+alpha**2/16
    B=A*alpha/2-alpha**2/8
    C=A*A-A*alpha/2+3*alpha**2/16
    J=A*A-A*alpha/6+alpha**2/16
    pref=(pi/alpha)**3/(2*pi*pi)*sqrt(pi*alpha/2)
    assert abs(J-C/3-2*A*A/3)<1e-12 and P>0 and C/3>2*B>0
    return A,P,B,C,J,pref
def action(A,gamma,eta,d,v,n,ds):
    # Coordinates in rest-frame Fourier variables. In the lab, kx'=Γ kx.
    G=1/(1-v*v)
    angles=grid(0,1,n//4)
    out=[];continuity=0.
    for u,w in grid(0,10,n):
        p2=alpha*u*u
        rho=A-p2/4
        sig=rho+gamma*p2/2
        vals=[]
        for z,dw in angles:
            st=sqrt(1-z*z)
            tau=rho+(1-z*z)*p2/4
            txy=-p2*z*st/4
            density=rho+G*v*v*tau
            jx=v*G*tau
            jy=v*sqrt(G)*txy
            continuity=max(continuity,abs(sqrt(G)*v*z*density-sqrt(G)*z*jx-st*jy))
            vector=(density**2-d*(jx**2+jy**2))/(1+(1-d)*G*v*v*z*z)
            scalar=(sig+(1+gamma)*G*v*v*tau)**2/(1+(1-ds)*G*v*v*z*z)
            vals.append(dw*(scalar-eta*vector))
        out.append(w*exp(-.5*u*u)*fsum(vals))
    assert continuity<1e-12
    return fsum(out)*sqrt(2/pi/G),continuity
def test(j,gamma,eta,d,n,ds=1.):
    A,P,B,C,J,pref=moments(j)
    delta=2*(1+gamma)*(P+gamma*B)-eta*(2*P-C/3-d*(J-C/3))
    D=A*alpha/2-3*alpha**2/8
    F=3*alpha**2/4
    S=C+2*gamma*D+gamma**2*F
    assert 4*P>(C+2*D+F)/3
    delta+=(ds-1)*S/3
    static,_=action(A,gamma,eta,d,0,n,ds)
    def estimate(v):
        val,err=action(A,gamma,eta,d,v,n,ds)
        return (val-static)/(v*v)+.5*static,err
    a,ea=estimate(.005)
    b,eb=estimate(.0025)
    observed=(4*b-a)/3
    assert abs(delta-observed)<2e-7,(delta,observed)
    if 0<=eta<1 and eta<1+gamma and d>=0 and (ds==1 or abs(eta+gamma-1)<1.e-12):assert delta>0
    return dict(j=j,gamma=gamma,eta=eta,d=d,ds=ds,slow=1-eta,light=1+gamma-eta,
                relative_lensing=(1+gamma-eta)/(2*(1-eta)) if eta!=1 else None,
                scalar=pref*(2*(1+gamma)*(P+gamma*B)+(ds-1)*S/3),vector=pref*eta*(-2*P+C/3+d*(J-C/3)),
                gap_per_kappa=pref*delta,integrated_per_kappa=observed*pref,
                gap_per_calibrated=pref*delta/(1-eta) if eta<1 else None,
                normalized_error=abs(delta-observed)/A**2,
                current_residual=max(ea,eb))
rows=[]
for j in (0,3):
    A,P,B,C,J,pref=moments(j)
    for gamma,eta in ((1,0),(.75,.25),(.5,.5),(.1,.9),(.01,.99),(-.5,.49),(-.95,.049),(1,1.1)):
        for d in (.001,1.,2.):
            z=test(j,gamma,eta,d,128)
            c=test(j,gamma,eta,d,64)
            z['grid_change']=abs(z['integrated_per_kappa']-c['integrated_per_kappa'])/(pref*A**2)
            rows.append(z)
            if d==1.:print(j,gamma,eta,z['gap_per_kappa'],z['gap_per_calibrated'])
    for gamma in (.01,.1,.5,1.):
        for ds in (.001,2.):
            z=test(j,gamma,1-gamma,.001,128,ds)
            c=test(j,gamma,1-gamma,.001,64,ds)
            z['grid_change']=abs(z['integrated_per_kappa']-c['integrated_per_kappa'])/(pref*A**2)
            rows.append(z)
    # Formal cancellation at fixed gamma=.5 and eta=.5, violating positivity.
    gamma=eta=.5
    req=(2*P-C/3-2*(1+gamma)*(P+gamma*B)/eta)/(J-C/3)
    assert req<0
    print('required d',req)
    z=test(j,gamma,eta,req,128)
    assert abs(z['gap_per_kappa'])<1e-9
    rows.append(z)
print('max error',max(z['normalized_error'] for z in rows),max(z.get('grid_change',0) for z in rows),max(z['current_residual'] for z in rows))
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+chr(10))
