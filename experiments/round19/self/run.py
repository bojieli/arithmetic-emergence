"""Linearized four and five dimensional fields of a log rotor, standard library."""
from math import pi,sqrt,exp,log,fsum,erf
from pathlib import Path
import json
A=.1
L=12
C=L*(pi/A)**1.5
def st(r,mode):
    k=2*pi*mode/L
    a=exp(-A*r*r/2)
    d=-A*r*a
    # Stress computed from raw kinetic, gradient and potential densities.
    t=sqrt(1+k*k+3*A)*a
    z=k*a
    potential=.5*(1+A-A*log(a*a))*a*a
    lag=.5*(t*t-z*z-d*d)-potential
    return [L*x for x in [t*t-lag,d*d+lag,lag,z*z+lag,t*z]]
def solve(mode,n):
    h=1/n;k=2*pi*mode/L
    E=(1+3.5*A+k*k)*C
    P=(k*k-.5*A)*C
    J=sqrt(1+k*k+3*A)*k*C
    data=[]
    for i in range(24*n):
        r=(i+.5)*h
        e,pr,pt,p,j=st(r,mode)
        v=4*pi*r*r*h
        tr=pr+2*pt
        tr5=-e+tr+p
        # g00 variables normalized so h00=2 G U; same factor for C_ss etc.
        data.append([x*v for x in [e,tr,p,j,e+tr,2*(e+tr5/3),2*(tr/3-tr5/3),2*(p-tr5/3),2*j]])
    e,tr,p,j,t4,t5,x5,z5,cross=[fsum(x) for x in zip(*data)]
    expected=[E,0,P,J,E,(4*E+2*P)/3,2*(E-P)/3,2*(E+2*P)/3,2*J]
    err=max(abs(x-y)/E for x,y in zip([e,tr,p,j,t4,t5,x5,z5,cross],expected))
    assert err<1e-12
    # Independent spherical Poisson integration using discrete flux, matched to exterior.
    # For U=∫source/|x-y|, -r² U'=∫_0^r source dV.
    def field(col):
        tot=0.;f=[]
        for i,d in enumerate(data):
            tot+=d[col]; f.append(tot)
        U=tot/24
        samples={}
        for i in range(24*n-1,0,-1):
            U+=h*(f[i-1]+f[i])*0.5/((i*h)*((i+1)*h))
            if i%n==0 and i//n in [1,3,6,10,16]:samples[i//n]=U/E
        return samples
    u4,u5,us=map(field,[4,5,7])
    # U4 source C f times [ω²+2A−A²r²], f unit integral. Δf=(4A²r²−6A)f.
    exact=lambda r:erf(sqrt(A)*r)/r + pi*C/E*(A/pi)**1.5*exp(-A*r*r)
    fe=max(abs(u4[r]-exact(r)) for r in u4)
    projection=max(abs(u5[r]-.5*us[r]-u4[r]) for r in u4)
    assert projection<1e-12
    return dict(mode=mode,n=n,E=e,noncompact_pressure=tr,compact_pressure=p,J=j,
                pressure_fraction=p/e,current_fraction=j/e,
                projected_mass=t4,einstein_frame=t5-z5/2,adm=x5+z5/2,
                five_dust_normalized_mass_ratio=.75*t5/e,
                gamma=x5/t5,lensing_relative_to_orbit=(1+x5/t5)/2,
                monopole_error=err,radial_error=fe,projection_error=projection,
                U4=u4,U5=u5,Ucompact=us)
runs=[solve(r,n) for r in [0,1,3,-1,-3] for n in [4,8,16,32,64]]
for a,b in zip(runs,runs[1:]):
    if a['mode']==b['mode']:assert 3.95 < a['radial_error']/b['radial_error'] < 4.05
def pair(a,b):
    x=a['pressure_fraction'];y=b['pressure_fraction']
    j=a['current_fraction'];k=b['current_fraction']
    tensor=2*(1+x*y-2*j*k-(1-x)*(1-y)/3)
    split=1+(1+2*x)*(1+2*y)/3-4*j*k
    assert abs(split-tensor)<1e-12
    return dict(no_scalar=1-4*j*k,a=a['mode'],b=b['mode'],tensor=tensor,scalar_extra=(1+2*x)*(1+2*y)/3,
                mixed_extra=-4*j*k,relative_to_dust=.75*tensor)
fine=runs[4::5]
pairs=[pair(x,y) for x in fine for y in fine]
for x in fine[:3]:print(*(x[k] for k in ['mode','E','pressure_fraction','current_fraction','five_dust_normalized_mass_ratio','gamma','lensing_relative_to_orbit','radial_error']))
print([(t['a'],t['b'],t['relative_to_dust']) for t in pairs[:15]])
Path(__file__).with_name('results.json').write_text(json.dumps(dict(alpha=A,L=L,runs=runs,pairs=pairs),indent=2)+'\n')
