"""Independent separable-envelope Hill problem with its log zero resolved by a change of variable."""
import math,json
from pathlib import Path
from gpu import harper
lam=harper()[0]
def coeff(s):
    if s>=1:return 0.,0.
    if s==0:return math.pi/math.sqrt(1.3),1.1
    angle=(math.pi/2)*s*(2-s)
    # Separate small sine and small cosine limits.
    if s<.5:
        z=math.sin(angle)**2
        r=1-z;lg=math.log1p(-z)
    else:
        r=math.sin((math.pi/2)*(1-s)**2)**2
        z=1-r;lg=math.log(r)
    return math.pi*(1-s)/math.sqrt(1.4+.1*r*lg/z),1.1-.1*lg
def integrate(s,n):
    h=s/n
    g=[coeff(h*i/2 if i<2*n else s) for i in range(2*n+1)]
    return h,g,h/6*(g[0][0]+g[-1][0]+4*sum(x for x,y in g[1::2])+2*sum(x for x,y in g[2:-1:2]))
def advance(x,p,shift,grid):
    h,g,_=grid
    for j in range(0,len(g)-1,2):
        a,b=g[j];c,d=g[j+1];e,f=g[j+2]
        k1=a*p;l1=-a*(b+shift)*x
        k2=c*(p+.5*h*l1);l2=-c*(d+shift)*(x+.5*h*k1)
        k3=c*(p+.5*h*l2);l3=-c*(d+shift)*(x+.5*h*k2)
        k4=e*(p+h*l3);l4=-e*(f+shift)*(x+h*k3)
        x+=h*(k1+2*k2+2*k3+k4)/6
        p+=h*(l1+2*l2+2*l3+l4)/6
    return x,p
def matrix(grid,delta):
    a,c=advance(1.,0.,delta,grid);b,d=advance(0.,1.,delta,grid)
    return a,b,c,d
def matvec(M,x):
    a,b,c,d=M
    return a*x[0]+b*x[1],c*x[0]+d*x[1]
def solve(n):
    q=integrate(1,n);T=q[2]
    F=math.sqrt(1.3+.25*lam)
    duration=60*math.sqrt(1-.35**2/1.01)
    periods=int(duration/(2*T))
    tail=duration-periods*2*T
    lower,upper=0.,1.
    for _ in range(40):
        m=(lower+upper)/2
        if integrate(m,128)[2]<min(tail,2*T-tail):lower=m
        else:upper=m
    rest=integrate((lower+upper)/2,n)
    results=[]
    for k in (0,1/4096,1/1024,1/256,1/64,1/16,1/8,.2/lam,.25):
        delta=k*lam
        a,b,c,d=matrix(q,delta)
        assert abs(a*d-b*c-1)<1e-8
        trace=2*(a*d+b*c)
        rate=math.acosh(max(1,abs(trace)/2))/(2*T)
        if k in (0,.2/lam):assert abs(trace+2)<1e-4
        elif k<.2/lam:assert trace<-2
        else:assert abs(trace)<2
        v=1,1j*F
        for _ in range(periods):v=matvec((a*d+b*c,2*b*d,2*a*c,a*d+b*c),v)
        if tail<=T:v=matvec(matrix(rest,delta),v)
        else:
            x,p=matvec((a,b,c,d),v)
            x,p=matvec((d,-b,-c,a),(x,-p))
            x,p=matvec(matrix(rest,delta),(x,p))
            v=x,-p
        gain=(abs(v[0])**2+abs(v[1])**2)/(1+F*F)
        results.append(dict(kappa=k,trace=trace,C=a,Sprime=d,rate=rate,power=gain))
    return dict(steps=n,lambda_cell=lam,edge=.2/lam,quarter=T,time=duration,rows=results)
if __name__=='__main__':
    out=[solve(n) for n in (512,2048,8192)]
    for row in out[-1]['rows']:print('%.6g %.9g %.6g %.6g'%(row['kappa'],row['trace'],row['rate'],row['power']))
    print('quarter,edge',out[-1]['quarter'],out[-1]['edge'])
    print('gain diff',max(abs(x['power']-y['power']) for x,y in zip(out[-2]['rows'],out[-1]['rows'])))
    Path('hill.json').write_text(json.dumps(out,indent=1)+'\n')
