from math import sin,cos,pi,sqrt,acos,log,exp,erf
import json,cmath
from pathlib import Path
root=Path(__file__).resolve().parent
K0=.20890894205034952
A=84.79318771573914
B=35.209983648649875
dt=.2
f=[.2*log(v)-.8 for v in (A,B,B,A)]
r=1+.04*f[0]
e=[2/(1+r),2*r/(1+r)];e+=e[::-1]
av=lambda x:sum(x)/len(x)
Z=1/av([1/(e[i]*e[i-1]) for i in range(4)])
E2,E3,E4,E6=[av([v**n for v in e]) for n in (2,3,4,6)]
def cell(m,kx=0.,ky=0.):
    # complex Bloch momentum per microscopic site
    a=[1.]*5
    u=cmath.exp(1j*kx)
    for _ in range(150):
        v=[a[(i+1)%5]*u+a[i-1]*u.conjugate()+(4+2*cos(2*pi*m*i/5+ky))*a[i] for i in range(5)]
        L=sqrt(sum(abs(t)**2 for t in v)/sum(abs(t)**2 for t in a))
        a=[t/v[0] for t in v]
    return 8-L,[abs(t) for t in a]
def coeff(m,s):
    l,x=cell(m)
    K=K0*s*s;H=1+K0-K
    def curv(k,axis):
        return (cell(m,k if axis==0 else 0,k if axis else 0)[0]-l)/k**2
    cx,cy=[(4*curv(.002,j)-curv(.004,j))/3 for j in range(2)]
    assert abs(cx-cy)<1.e-7
    a,b,c,d=1.,0.,0.,1.
    y,z,t,w=0.,0.,0.,0.
    for i in range(4):
        h=2+.04*(f[i]-K*l)
        y,z,t,w=h*y-t-.04*a,h*z-w-.04*b,y,z
        a,b,c,d=h*a-c,h*b-d,a,b
    theta=acos((a+d)/2);omega=theta/(.8*s)
    p=(cmath.exp(-1j*theta)-a)/b
    derivative=-(y+w)/(2*sin(theta)*.8*s)
    zeta=p.imag*av([j*j for j in x])/(2*dt*s)
    u,v=1.,p
    modes=[]
    for i in range(4):
        modes.append(abs(u))
        u,v=(2+.04*(f[i]-K*l))*u-v,u
    assert abs(u-cmath.exp(-1j*theta))<1.e-10
    alpha=.001*K*l*av([t*t*q for t,q in zip(modes,e)])*av([j*j for j in x])/(2*s*s*zeta)
    ax=derivative*s*s*(H+.04*K)
    tr=derivative*s*s*(H+.04*K*cx)
    D=(ax+2*tr)/3
    stiff=E2*(H+.04*K)
    beta6=E6*s*s
    R=(beta6*D**4/(stiff*alpha**4))**(1/6)
    F=D/(alpha*R**2)
    amp=sqrt(stiff*F/(alpha*R**2))
    return dict(m=m,eps=s,lam=l*K,bloch=cx,omega=omega,zeta=zeta,alpha=alpha,ax=ax,tr=tr,
                anisotropy=ax/tr-1,D=D,stiff=stiff,beta6=beta6,R=R,F=F,amp=amp,modes=modes,
                wavelength=2*pi*sqrt(stiff/Z)/omega,period=2*pi/omega,quartic_scale=stiff/(E4*F*F*R*R))
def scale(c,p):
    N=p['N'];s=c['eps'];d=c['D'];a=c['alpha'];R=c['R']/N;F=c['F']*N**2;u=c['amp']*N**2
    nu=d/R**2
    M=4*pi*u*u*R**3
    rms=R*p['rms'];phi=F*p['phi'];chi=u*p['peak']/sqrt(c['zeta'])
    peak=max(s*(phi*g+chi*b) for g,b in zip(e,c['modes']))
    freq=abs(p['mu'])*nu
    q=sqrt(p['K'])/R
    core=c['beta6']*phi**2/E4
    quart=c['quartic_scale']/N**2
    assert abs(c['beta6']*F**4*R**2/c['stiff']/N**6-1)<1e-10
    assert abs(a*u*u*R*R/(c['stiff']*F)-1)<1e-10
    return dict(m=c['m'],eps=s,N=N,rms=rms,sites=rms/(s*dt),peak=peak,neutral=s*phi,
      charged=s*chi,normalized_mean=phi,action=M,restEnergy=c['omega']*M,
      frequency_deficit=freq,binding_time=1/freq,ticks=1/(freq*dt*s),full_beat=2*pi/freq,
      energy_per_action=p['E']*nu,deficit_fraction=freq/c['omega'],q_rms=q,
      envelope_wavelength=2*pi/q,dispersion_error=(s*q)**2/12,
      quasi_static=(freq*rms)**2*Z/c['stiff'],saturation=1-1/sqrt(1+(max(e)*phi)**2),
      box8_sites=8*rms/(dt*s),box8_min_bytes=2*8*5*(8*rms/(dt*s))**3,
      quartic_equal=core,quartic_unit=quart,quartic_wall=quart*p['sink']/p['cubic20'],
      quartic_1pct_loss=.01*quart/p['cubic20'],sink5=p['sink'],flux=p['flux'])
def shapes():
    # Add radial integrals of the archived profile without changing its equations.
    path=root/'../../round125/dilute'
    s=(path/'radial.py').read_text()
    patch=''' J3=sum(v*y**3 for v,y,d in zip(w,b,r) if d<=20*sqrt(dot(a,[u*u*q for u,q in zip(r,a)])/M))
 return dict(cubic20=J3,radial='''
    d={}
    exec(s.replace(' return dict(radial=',patch),d)
    archive=json.loads((path/'results.json').read_text())
    out=[]
    for N in (1,.5,.25,.125,.0625):
        q=d['solve'](N,5,.005)
        ref=next(v for v in archive if v['p']==5 and v['N']==N and v['h']==.005)
        for key in ('mu','K','E','peak','rms','phi','flux','sink'):assert abs(q[key]-ref[key])<1e-10
        out.append(q)
    return out
if __name__=='__main__':
    ref=shapes()
    coef=[coeff(m,s) for m in [1,2] for s in (1,.5,.125,1/32)]
    data=[scale(c,q) for c in coef for q in ref]
    w=6*sqrt(pi/2)
    gaussian=dict(rms=w*sqrt(1.5),peak=2/pi**.25/w**1.5,phi=2/sqrt(pi)/w,mu=-4.5/w**2,E=-1.5/w**2)
    (root/'results.json').write_text(json.dumps(dict(coeff=coef,runs=data,shapes=ref,gaussian=gaussian),indent=2)+'\n')
    print(coef[0],coef[4],gaussian)
    for r0 in data:
        if r0['N'] in (1,.25) and r0['eps'] in (1,.125):print(*['%g'%r0[k] for k in ('m','eps','N','rms','sites','peak','binding_time','ticks','quartic_equal','quartic_1pct_loss','action')])
    print(data[0])
