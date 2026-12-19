from math import pi,sin,sqrt,exp,expm1,fsum,log2
from pathlib import Path
import json
alpha=pi/6
def traces(t,h,n=0):
    p=round(12/h**2)
    if n==0:n=max(128,int(40*sqrt(t)/h)//2*2)
    def part(count,arg,mid):
        off=.5 if mid else 0
        # Use reflection symmetry and truncate indices whose exponent exceeds 50.
        end=min(count//2,int(.5*count*sqrt(50/arg))+1)
        start=0 if mid else 1
        samples=[arg*sin(pi*(j+off)/count)**2 for j in range(start,end)]
        samples*=2
        if not mid:
            samples.append(0.)
            samples.append(arg)
        z=fsum(exp(-x) for x in samples)
        return z,2*fsum(x*exp(-x) for x in samples)/z
    x,dx=part(n,4*t/h**2,True)
    m=min(p,max(128,int(40*sqrt(t)/h**2)//2*2))
    if n>1.5*max(128,40*sqrt(t)/h):m=min(2*m,p)
    y,dy=part(m,4*t/h**4,False)
    y*=p/m
    return ((x/(n*h))**3*y,3*dx,dy)
def rotor(u,neutral=False):
    # Excess frequency u=sqrt(omega**2-1).
    return (u**3+2*fsum(max(0,u*u-(alpha*j)**2)**1.5 for j in range(1,1+int(u/alpha)) if not neutral))/(6*pi*pi)
def magnetic(w):
    # Group by the product j=(2n+1)k
    return w**3/(6*pi*pi)+sum(coef[j]*sqrt(max(0,w*w-alpha*j)) for j in range(1,1+int(w*w/alpha)))/(6*pi)
def bose(x):
    if x==0:return .5
    y=exp(-x)
    return y*(x+y-1)/(1-y)**2
def energy(T,n,xmax):
    # Midpoint integral. Lower threshold m/T for mass m.
    d=xmax/n
    U=U0=M=0.
    for i in range(n):
        x=(i+.5)*d
        y=x+1/T
        u=sqrt(T*x*(2+T*x))
        z=bose(y)
        U+=rotor(u)*z
        U0+=u**3/(6*pi*pi)*z
        M+=magnetic(T*x)*bose(x)
    return [s*T*d for s in (U,U0,M)]
coef=[0]*(int((4*36)**2/alpha)+2)
for k in range(1,len(coef)):
    for j in range(k,len(coef),2*k):coef[j]+=k
dens=[]
for u in (.2,.4,.6,1.,2.,4.,8.,16.,32.,64.):
    w=sqrt(1+u*u)
    dens.append(dict(u=u,omega=w,rotor=rotor(u),ratio=rotor(u)/rotor(u,True),slope=log2(rotor(u)/rotor(.5*u)),magnetic=magnetic(u)))
print('counts',[(x['u'],x['slope']) for x in dens])
rows=[]
for h in (.5,.25,.125,.0625,.03125,.015625,1/256,1/1024):
    for t in (40,10,1,.1,h,h*h,h**3,h**4,h**5):
        z,b,r=traces(t,h)
        z2,b2,r2=traces(t,h,2*max(128,int(40*sqrt(t)/h)))
        assert abs(z/z2-1)<1e-10 and abs(b-b2)<1e-10
        e=.0001
        fd=(traces(t*exp(-e),h)[0]/traces(t*exp(e),h)[0]-1)/e
        assert abs(fd-b-r)<.002
        rows.append(dict(h=h,t=t,trace=z,base=b,internal=r,dimension=b+r))
print("trace",rows[-9:])
therm=[]
for T in (.01,.025,.05,.1,.25,.5,1,2,4):
    a=energy(T,768,32)
    b=energy(T,1728,36)
    check=[abs(x/y-1) for x,y in zip(a,b)]
    print('thermal',T,b,b[0]/b[1],max(check))
    therm.append(dict(T=T,rotor=b[0],neutral=b[1],magnetic=b[2],ratio=b[0]/b[1],changes=check))
assert abs(dens[-1]['slope']-4)<1e-4
Path(__file__).with_name('results.json').write_text(json.dumps(dict(counts=dens,traces=rows,thermal=therm),indent=2)+'\n')
