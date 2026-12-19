from math import sqrt,cosh,sin,cos
from cmath import phase
import json
from pathlib import Path
def lapse(x):return 1-.25/cosh(x/6)**2
B=lapse(12)
E=B/sqrt(1-.4**2)
def rays(k,n,v):
    a=[0.,0.,0.]
    for j in range(n):
        r=lapse((24*k*(j+.5)/n)%24-12)
        e=B/sqrt(1-v*v)
        u=sqrt(1-(r/e)**2)
        for i,f in enumerate((1/r,1/r/u,r/e/u)):a[i]+=24*f/n
    return a
def scatter(k,n,m,w,law):
    # outgoing solution at the receiver, derivative with respect to optical length
    K=sqrt(w*w-(B*m)**2)
    f,p=1+0j,1j*K
    for j in range(n-1,-1,-1):
        r=lapse(24*((k*(2*j+1))%(2*n))/(2*n)-12)
        d=24/n/r
        z=r if law=='metric' else B
        q=sqrt(w*w-(m*z)**2)
        c,s=cos(q*d),sin(q*d)
        f,p=c*f-s*p/q,q*s*f+c*p
    a=.5*(f+p/(1j*K));b=f-a
    t=1/a;r=b/a
    assert abs(abs(t)**2+abs(r)**2-1)<1e-10
    return t,r
def measure(k,n,m,law):
    w=m*E
    def get(dm=0,dw=0):return scatter(k,n,m+dm,w+dw,law)[0]
    t,r=scatter(k,n,m,w,law)
    h=min(.0001,.0001*m)
    def deriv(a,b):
        def d(h):return phase(get(a*h,b*h)/get(-a*h,-b*h))/(2*h)
        return (4*d(h/2)-d(h))/3
    return dict(folds=k,cells=n,mass=m,law=law,power=abs(r)**2,delay=deriv(0,1),proper=-deriv(1,0))
R=[dict(k=k,v=v,times=rays(k,32768,v)) for v in (.15,.4,.75,.95) for k in (1,2,4)]
s=[measure(k,n,m,'metric') for n in (1024,4096,16384) for m in (.125,.25,.5,1,2,4,8,16,32,64) for k in (1,2,4)]
s.extend(measure(k,4096,4,'flat_mass') for k in (1,2,4))
for r in R[3:6]:print(r)
for r in s:
    if r['cells']==16384 and (r['folds']==1 or r['mass'] in (.25,64)) or r['law']!='metric':print(r)
Path('results.json').write_text(json.dumps(dict(rays=R,scattering=s),indent=2)+'\n')

assert all(abs(x['times'][0]-27.51871111669)<1e-7 for x in R)
for x in s:
    if x['cells']==16384 and x['mass']==64:
        assert abs(x['delay']-50.439168884)<.001
        assert abs(x['proper']-37.35433492)<.001
