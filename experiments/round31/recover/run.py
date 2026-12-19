"""Log rotor causal ambiguity. Pure Python, standard library only."""
import math as m,cmath,json
from pathlib import Path
from fractions import Fraction as F
a=.1
v=.6
g=1/m.sqrt(1-v*v)
k=2*m.pi*2/12
w=m.sqrt(1+3*a+k*k)
base=(m.pi/a)**1.5*g*(w*w+a/2)
L=7.
width=1.
I=sum(F(2*(-1)**j*m.comb(8,j),2*j+1) for j in range(9))
b=m.sqrt(base/((m.pi/a)*width*float(I)))
def snap(x,t):
    y=g*(x-v*t)
    z=cmath.exp(1j*w*g*(t-v*x)-a*y*y/2)
    return z,(1j*w*g+a*g*v*y)*z
def data(x,mult):
    u,p=snap(x,0)
    bump=max(0.,1-((abs(x)-L)/width)**2)**4
    return u,p+b*mult*bump*cmath.exp(-1j*w*g*v*x)
def tails(X,R):
    U=m.sqrt(a)*g*X
    V=a*R**2
    P=m.erf(U)
    B=1-m.exp(-V)
    return m.erfc(U)+P*m.exp(-V)+a*(g*g*U*m.exp(-U*U)*B/m.sqrt(m.pi)+V*m.exp(-V)*P)/(g*g*(w*w+a/2))
def simpson(f,x,y,n):
    assert n%2==0
    h=(y-x)/n
    return h/3*(f(x)+f(y)+sum((2+2*(j%2))*f(x+j*h) for j in range(1,n)))
def sphere(R):
    # For |x| <= R integrate from transverse radius sqrt(R^2-x^2) to infinity.
    U=m.sqrt(a)*g*R
    outside=m.erfc(U)+a*U*m.exp(-U*U)/((w*w+a/2)*m.sqrt(m.pi))
    def ring(x):
        y=R*R-x*x
        return m.pi/a*m.exp(-a*(g*g*x*x+y))*(g*g*w*w+a*a*g**4*x*x+a*a*y)
    return outside+2*simpson(ring,0,R,2048)/base
def check_cylinder(X,R):
    axial=lambda x:m.exp(-a*g*g*x*x)
    radial=lambda r:2*m.pi*r*m.exp(-a*r*r)
    intx=lambda f:simpson(f,-X,X,8192)
    intr=lambda f:simpson(f,0,R,8192)
    return 1-(intx(lambda x:axial(x)*(g*g*w*w-a+a*a*g**4*x*x))*intr(radial)+intx(axial)*intr(lambda r:a*a*r*r*radial(r)))/base
def check_initial(mult):
    def dens(x,c):
        u,p=data(x,c)
        q=abs(u)**2
        ux=(-1j*w*g*v-a*g*g*x)*u
        return (m.pi/a)*.5*(abs(p)**2+abs(ux)**2+(1+3*a+k*k-a*m.log(q))*q)
    return simpson(lambda x:dens(x,mult),-32,32,8192)/base
def evolve(n):
    # A radius-one explicit stencil, with Courant factor 1/2.
    h=1/n;dt=h/2;M=18*n
    x=[j*h for j in range(-M,M+1)]
    def acceleration(u):
        return [(p+r-2*q)*n*n+(a*m.log(max(1e-300,abs(q)**2))-1-2*a-k*k)*q for p,q,r in zip([0j]+u,u,u[1:]+[0j])]
    def start(c):
        u,p=map(list,zip(*(data(y,c) for y in x)))
        f=acceleration(u)
        return u,[z-dt*s+dt*dt*.5*y for z,s,y in zip(u,p,f)]
    def step(u,old):
        return [2*z-y+dt*dt*s for z,y,s in zip(u,old,acceleration(u))],u
    u,p=start(0)
    z,q=start(1)
    obs=slice(M-n,M+n+1)
    before=0; err=0;after={}
    for j in range(12*n+1):
        t=j*dt
        if t<=2:
            before=max(before,max(abs(s-r) for s,r in zip(u[obs],z[obs])))
            err=max(err,abs(u[M]-snap(0,t)[0]))
        if t in [4.5,5,5.5,6]:
            after[str(t)]=abs(z[M+n]-u[M+n])
        if j<12*n:
            u,p=step(u,p);z,q=step(z,q)
    return dict(n=n,trace_difference=before,center_discretization=err,right_edge_differences=after)
radii=[]
for R in (2.,4.,6.,8.,10.,12.,15.):
    loss=tails(R,R)
    numeric=check_cylinder(R,R)
    assert abs(loss-numeric)<1e-9
    assert loss<sphere(R)<tails(R/m.sqrt(2),R/m.sqrt(2))
    radii.append(dict(R=R,cylinder_missing=loss,integrated=numeric,ball_missing=sphere(R),ball_upper=tails(R/m.sqrt(2),R/m.sqrt(2))))
energy=[dict(multiplier=c,relative=check_initial(c)) for c in [0,1,3]]
assert all(abs(x['relative']-1-x['multiplier']**2)<1e-10 for x in energy)
runs=[evolve(n) for n in [16,32,64]]
assert all(x['trace_difference']==0 and x['right_edge_differences']['6.0']>1000*x['right_edge_differences']['4.5'] for x in runs)
out=dict(alpha=a,v=v,gamma=g,k=k,omega=w,E0=base,b=b,bump_integral=str(I),radius=radii,energy=energy,traces=runs)
print(json.dumps(out,indent=2))
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
