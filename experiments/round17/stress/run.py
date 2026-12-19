"""Weak gravity of a static Skyrme clock. Solver adapted from round15/oscillator."""
import math as m, json, tempfile, subprocess, os
from pathlib import Path
pi=m.pi
def solve(R,n,mu,k=1):
    N=R*n;h=1/n
    f=[pi*(1-i*h/m.sqrt(i*i*h*h+2.5*k/(1+mu))) for i in range(N+1)]
    f[-1]=0.
    def evaluate(f,full=True):
        e2=[];e4=[]
        if full:g=[0.]*(N+1);d=[0.]*(N+1);a=[0.]*N
        for i in range(N):
            r=(i+.5)*h;u=(f[i+1]-f[i])*n;t=(f[i+1]+f[i])*.5
            x=m.sin(t)**2;y=u*u;r2=r*r
            e2.append(.5*r2*y+x+2*mu*mu*r2*m.sin(.5*t)**2);e4.append(k*x*(y+.5*x/r2))
            if full:
                s=m.sin(2*t);b=.5*r2+k*x
                p=.5*h*(s*(1+k*(y+x/r2))+mu*mu*r2*m.sin(t))
                g[i]+=p-2*b*u; g[i+1]+=p+2*b*u
                z=.25*h*(2*m.cos(2*t)*(1+k*(y+x/r2))+k*s*s/r2+mu*mu*r2*m.cos(t))
                d[i]+=z-2*k*s*u+2*b*n
                d[i+1]+=z+2*k*s*u+2*b*n
                a[i]=z-2*b*n
        E=m.fsum(e2)*h;F=m.fsum(e4)*h
        if full:return E,F,g,d,a
        return E+F
    for it in range(30):
        E,F,g,d,a=evaluate(f)
        pivots=[]
        for i in range(1,N):
            if i>1:
                q=a[i-1]/d[i-1];d[i]-=q*a[i-1];g[i]-=q*g[i-1]
            if d[i]<=0:raise ValueError((R,n,i,it,d[i]))
            pivots.append(d[i])
        step=[0.]*(N+1)
        for i in range(N-1,0,-1):step[i]=(-g[i]-a[i]*step[i+1])/d[i]
        scale=1
        if max(map(abs,step))<1e-12:break
        while scale>1e-6:
            cand=[x+scale*y for x,y in zip(f,step)]
            if evaluate(cand,False)<=E+F+1e-14:break
            scale*=.5
        assert scale>1e-6
        f=cand
    else:raise ValueError('no convergence')
    E,F,g,d,a=evaluate(f)
    return f
def test(R,n,mu=2):
    f=solve(R,n,mu);h=1/n
    cells=[];p=[]
    e2=e4=ev=0.
    for i in range(n*R):
        r=(i+.5)*h; t=.5*(f[i+1]+f[i])
        a=((f[i+1]-f[i])*n)**2;b=(m.sin(t)/r)**2
        v=2*mu**2*m.sin(.5*t)**2
        e=.5*a+b; q=a*b+b*b*.5
        rho=e+q+v
        pr=a*(1+2*b)-rho
        pt=b*(1+a+b)-rho
        weight=4*pi*h*r*r
        e2+=weight*e;e4+=weight*q;ev+=weight*v
        cells.append((r,weight,rho,pr,pt));p.append(pr)
    E=e2+e4+ev
    trace=m.fsum(w*(pr+2*pt) for r,w,rho,pr,pt in cells)
    assert abs(trace-(e4-e2-3*ev))<1e-8
    positive=m.fsum(w*max(0,pr+2*pt) for r,w,rho,pr,pt in cells)
    def lens(B):
        mass=pressure=trace_column=0.
        for r,w,rho,pr,pt in cells:
            u=m.sqrt(max(0.,1-(B/r)**2))
            mass+=w*rho*(1-u)
            pressure+=w*(pt*(1-u)+(pr-pt)*(1-u**3)/3)
            trace_column+=w*(rho-pr-2*pt)*(1-u)
        radial=0.
        for i in range(n*R):
            z=(i+.5)*h
            idx=m.hypot(B,z)*n-.5
            j=int(idx)
            if j>=len(p)-1:break
            radial+=p[j]+(idx-j)*(p[j+1]-p[j])
        alt=2*pi*B*B*h*radial
        return dict(impact=B,energy=mass/E,stress=pressure/E,stress_radial=alt/E,
                    GR=(mass+pressure)/E,matched_scalar=trace_column/E,clock_scalar=.5*trace_column/E,conformal_scalar=0.)
    return dict(R=R,n=n,mu=mu,E=E,E2=e2,E4=e4,V=ev,stress=trace,positive=positive,negative=trace-positive,M_GR=E+trace,M_scalar=E-trace,
                center=cells[0],lens=[lens(b) for b in (.125,.25,.5,.75,1.,1.5,2.,3.,4.,6.,8.)])
data=[test(r,n) for r,n in ((8,160),(12,160),(16,40),(16,80),(16,160),(16,320),(16,640))]
for row in data:
    print(row['R'],row['n'],row['E'],row['stress'],max(abs(x['stress']-x['stress_radial']) for x in row['lens']))
print(row)
assert abs(data[-1]['stress']/data[-1]['E'])<2e-7
assert abs(data[-1]['E']-data[-2]['E'])<3e-5
assert max(abs(x['stress']-x['stress_radial']) for x in data[-1]['lens'])<2e-6
change=max(abs(a[k]-b[k]) for a,b in zip(data[-1]['lens'],data[-2]['lens']) for k in ('GR','matched_scalar'))
print('change',change)
assert change<.0001
Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
