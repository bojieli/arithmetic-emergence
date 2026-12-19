"""Inverse time-delay experiment, standard library only."""
import math, statistics, random, json
from pathlib import Path
if not __debug__: raise RuntimeError("Enable assertions")
v=.4
def N(x):return 1-.25/math.cosh(x/6)**2
def q(x):return 1/N(x)
def integrate(f,a,b,n):
    h=(b-a)/n
    return h/3*sum((1 if j in (0,n) else 2 if j%2==0 else 4)*f(a+h*j) for j in range(n+1))
def rhs(x,p):
    gamma=math.hypot(1,p)
    return N(x)*p/gamma,-(1-N(x))*math.tanh(x/6)*gamma/3
def flight(h):
    x=-12.; p=v/math.sqrt(1-v*v)
    for k in range(math.ceil(100/h)):
        i,j=rhs(x,p)
        a,b=rhs(x+h*i/2,p+h*j/2)
        c,d=rhs(x+h*a/2,p+h*b/2)
        e,f=rhs(x+h*c,p+h*d)
        delta=h*(i+2*a+2*c+e)/6
        if x+delta>=12:return h*(k+(12-x)/delta)
        p+=h*(j+2*b+2*d+f)/6
        x+=delta
    raise AssertionError

def cells(n):
    dx=24/n
    grid=[-12+i*dx for i in range(n+1)]
    return grid,[N(x) for x in grid],[integrate(q,x,x+dx,128)/dx for x in grid[:-1]]

def decode(dx,rates,mean):
    # All inputs are clock and link measurements, plus spacing and launch speed.
    Q=[1/r for r in rates]
    slopes=[(-3*Q[0]+4*Q[1]-Q[2])/2]+[(b-a)/2 for a,b in zip(Q,Q[2:])]+[(3*Q[-1]-4*Q[-2]+Q[-3])/2]
    E=rates[0]/math.sqrt(1-v*v)
    T=0.
    for i,(a,b) in enumerate(zip(Q,Q[1:])):
        l,r=slopes[i:i+2]
        mu=(a+b)/2+(l-r)/12
        c=30*(mean[i]-mu)
        # Quartic Bernstein enclosure of q on a cell.
        bounds=(a,a+l/4,(a+b)/2+(l-r)/6+c/6,b-r/4,b)
        if min(bounds)*E<=1:return None
        def f(u):
            z=a+u*(l+u*(3*(b-a)-2*l-r+u*(2*(a-b)+l+r)))+c*(u*(1-u))**2
            return z/math.sqrt(1-1/(E*z)**2)
        T+=dx*integrate(f,0,1,16)
    return T

def experiment(m,noise,truth,k=600,err=0):
    x,rates,light=cells(m);rng=random.Random(5127+m)
    errT=[]
    for _ in range(k):
        clocks=[a*(1+err*math.exp(-((x[i]+12)/2)**2)+noise*rng.gauss(0,1)) for i,a in enumerate(rates)]
        times=[a*(1+noise*rng.gauss(0,1)) for a in light]
        t=decode(24/m,clocks,times)
        if t is not None:errT.append(t-truth)
    errT.sort()
    return dict(cells=m,sigma=noise,bias_at_start=err,draws=k,uncertified=k-len(errT),
                clean=decode(24/m,rates,light),bias=statistics.mean(errT),rmse=math.sqrt(statistics.mean(t*t for t in errT)),
                quantiles=[errT[round(p*(len(errT)-1))] for p in (.025,.5,.975)])
def main():
    E=N(-12)/math.sqrt(1-v*v)
    out={'E':E,'rk4':[flight(h) for h in (.02,.01,.005,.0025)]}
    T=integrate(lambda x:q(x)/math.sqrt(1-(N(x)/E)**2),-12,12,8192)
    assert abs(out['rk4'][-1]-T)<1e-7
    out.update(truth=T,light=integrate(q,-12,12,8192))
    out['experiments']=[experiment(m,s,T) for s in (.001,.005) for m in (6,12,24,48)]
    out['experiments'].append(experiment(24,.001,T,err=.01))
    # Absolute second derivative bound, using q=1/N.
    # |N'| <= 1/12, |N''| <= 1/72, N>=3/4.
    out['q2_bound']=2*(1/12)**2/(.75**3)+(1/72)/(.75**2)
    out['certified_floor']=min(map(q, range(-12,13)))-out['q2_bound']/8
    assert out['certified_floor']>1/E
    out['examples']=[]
    for amp in (.05,.15):
        def qalt(x):
            return q(x)-amp*math.sin(math.tau*(x+12))**5 if -12<x<-11 else q(x)
        clockdiff=max(abs(qalt(x)-q(x)) for x in range(-12,13))
        terr=abs(integrate(qalt,-12,-11,1024)-integrate(q,-12,-11,1024))
        assert clockdiff==0 and terr<1e-12
        r=dict(amp=amp,light_diff=terr,clock_diff=clockdiff,lapse_at_probe=1/qalt(-11.75))
        if r['lapse_at_probe']>E:
            a,b=-12.,-11.75
            for _ in range(56):
                m=(a+b)/2
                if E*qalt(m)>1:a=m
                else:b=m
            r['turning_x']=m
        else:
            assert q(-12)-amp>1/E
            r['T']=T+integrate(lambda x:qalt(x)/math.sqrt(1-1/(E*qalt(x))**2)-q(x)/math.sqrt(1-1/(E*q(x))**2),-12,-11,1024)
        out['examples'].append(r)
    print(json.dumps(out,indent=1))
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
