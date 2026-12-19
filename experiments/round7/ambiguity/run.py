"""Static source admissibility, inverse ambiguities and two-side scattering."""
from math import sin,cos,sqrt,exp,pi
import json
from pathlib import Path
def profile(k,n,rev=False):
    d=24/n
    rates=[]
    for j in range(n):
        x=2*pi*k*(j+.5)/n
        g=.14-.055*cos(x)+.008*sin(x)**3
        rates.append(exp(-g))
    return rates[::-1] if rev else rates
B=exp(-.085)
def measure(r,m,e):
    dx=24/len(r)
    K=m*sqrt(e*e-B*B)
    # Unit outgoing amplitude on the right, reconstruct left amplitudes
    u,p=1.+0j,1j*K
    for z in reversed(r):
        q=m*sqrt(e*e-z*z);v=q*dx/z
        c,s=cos(v),sin(v)
        u,p=c*u-s*p/q,q*s*u+c*p
    a=(u+p/(1j*K))*.5;b=u-a
    t=1/a;ref=b/a
    assert abs(abs(t)**2+abs(ref)**2-1)<1e-10
    return t,ref
out=[]
for n in [1024,4096,16384]:
    for k in (1,2,4):
        u=profile(k,n)
        obs=dict(n=n,k=k,Rmin=min(u),Rmax=max(u),source_min=999,accel=0)
        for i,z in enumerate(u):
            from math import log
            g=-log(z);lap=(log(z/u[i-1])+log(z/u[(i+1)%n]))*(n/24)**2
            rho=.45**2*g-.35**2*lap
            obs['source_min']=min(obs['source_min'],rho)
            I=rho/z
            obs['accel']=max(obs['accel'],abs(.35**2*lap-.45**2*g+z*I))
        assert obs['source_min']>.006
        obs['light']=24*sum(1/x for x in u)/n
        obs['point']=[]
        for v in (.15,.4,.75,.95):
            e=B/sqrt(1-v*v)
            obs['point'].append(24*sum(1/(x*sqrt(1-(x/e)**2)) for x in u)/n)
        spec=[]
        for m in (.125,.25,.5,1,2,4,8,16):
            e=B/sqrt(.84)
            t,r=measure(u,m,e)
            t2,r2=measure(u[::-1],m,e)
            assert abs(t-t2)<1e-10 and abs(abs(r)-abs(r2))<1e-10
            spec.append(dict(m=m,power=abs(r)**2,Terror=abs(t-t2),Rerror=abs(abs(r)-abs(r2)),complex_distance=abs(r-r2)))
        obs['spectrum']=spec
        out.append(obs)
        if n==16384:print(k,obs['source_min'],obs['light'],obs['point'][1],[(round(x['power'],5),round(x['complex_distance'],6)) for x in spec])
assert max(abs(x['point'][1]-out[0]['point'][1]) for x in out)<1e-9
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
