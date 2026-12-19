"""Python 3, standard library. n=0 denotes continuum."""
import math,cmath,json
from math import pi,sin,sqrt
from pathlib import Path
alpha=.1
O=sqrt(1+2*alpha)
b=2*O**2-alpha
def C(r,n):
    B=pi*r/6
    return (2*n*n*sin(B/(2*n*n)))**2 if n else B*B
def D(r,k,n):
    return C(r,n)+((2*n*sin(k/(2*n)))**2 if n else k*k)
def nu(r,k,n):
    d=D(r,k,n)
    assert d>2*alpha
    return sqrt(d*(d-2*alpha)/(d+b+sqrt(b*b+4*O**2*d)))
def v(r,k,n):
    d=D(r,k,n);w=nu(r,k,n)
    return alpha/(d-w*w+2*O*w-alpha)
def root(r,s,n):
    diff=lambda k:nu(r,k,n)+nu(s,k,n)-nu(r+s,0,n)
    hi=pi*n if n else 100
    if diff(0)>0 or diff(hi)<0:return None
    lo=0
    for _ in range(64):
        k=(lo+hi)/2
        if diff(k)>0:hi=k
        else:lo=k
    return hi
def case(r,s,n):
    q=root(r,s,n)
    w=nu(r+s,0,n)
    result=dict(n=n,r=r,s=s,detuning=nu(r,0,n)+nu(s,0,n)-w,k=q)
    if q is None:return result
    a,c,e=v(r,q,n),v(s,q,n),v(r+s,0,n)
    A=alpha*(1+a+c-a*c);B=alpha*(a*c+a+c-1)
    coef=(A+e*B)/(2*((w+O)+(w-O)*e*e))
    assert abs(nu(r,q,n)+nu(s,q,n)-w)<1e-12
    result.update(rate=coef,forcing=[A,B],target=w)
    return result

def force_test(r,s,n,k,eps):
    # Two independent phase quadratures pick out the (1,1) Fourier coefficient.
    out=0j
    N=24
    for i in range(N):
        for j in range(N):
            x=cmath.exp(2j*pi*i/N);y=cmath.exp(2j*pi*j/N)
            f=eps*(x+y+v(r,k,n)*x.conjugate()+v(s,k,n)*y.conjugate())
            g=alpha*((1+f)*math.log(abs(1+f)**2)-f-f.conjugate())
            out+=(g+v(r+s,0,n)*g.conjugate())*(x*y).conjugate()
    return out.real/(N*N*eps**2)

def driven(r,s,n,k,T,dt):
    # Forced linearized two-component output at quadratic order, zero initial field.
    d=D(r+s,0,n)
    a,c=v(r,k,n),v(s,k,n)
    A=alpha*(1+a+c-a*c);B=alpha*(a*c+a+c-1)
    pump=nu(r,k,n)+nu(s,k,n)
    def fun(t,y):
        u,w,du,dw=y
        z=cmath.exp(-1j*pump*t)
        return du,dw,2j*O*du-d*u+alpha*(u+w)+A*z,-2j*O*dw-d*w+alpha*(u+w)+B*z
    def add(y,f,t):return tuple(a+b*t for a,b in zip(y,f))
    y=(0j,)*4
    for j in range(round(T/dt)):
        t=j*dt
        f=fun(t,y);g=fun(t+dt/2,add(y,f,dt/2))
        h=fun(t+dt/2,add(y,g,dt/2));l=fun(t+dt,add(y,h,dt))
        y=tuple(x+dt*(a+2*b+2*c+d)/6 for x,a,b,c,d in zip(y,f,g,h,l))
    return abs(y[0])

def gauss(r,s):
    m=lambda j:sqrt(1+3*alpha+C(j,0))
    E=lambda j:m(j)+alpha/(2*m(j))
    q=sqrt(((m(r+s)+m(0))**2-(m(r)+m(s))**2)*((m(r+s)+m(0))**2-(m(r)-m(s))**2))/(2*(m(r+s)+m(0)))
    gamma=lambda j:sqrt(1+(q/m(j))**2)
    return dict(r=r,s=s,carrier_shortfall=m(r+s)+m(0)-m(r)-m(s),matched_k=q,
                energy_excess=gamma(r)*E(r)+gamma(s)*E(s)-E(r+s)-E(0),
                momentum_excess=q*(E(r)/m(r)-E(s)/m(s)))
def main():
    scans=[]
    for n in [0,1,2,4,8,16]:
        rows=[case(r,s,n) for r in range(1,6) for s in range(r,6)]
        scans.append(dict(n=n,count=sum(t['k'] is not None for t in rows),
                          zeros=sum(t['detuning']==0 for t in rows),rows=rows))
    a=case(1,2,4);k=a['k']
    F=a['forcing'][0]+v(3,0,4)*a['forcing'][1]
    force=[force_test(1,2,4,k,t) for t in (.04,.02,.01,.005)]
    assert abs(force[-1]-F)<1e-5
    sim=[dict(k=q,T=T,dt=dt,magnitude=driven(1,2,4,q,T,dt)) for q in (k,0) for T,dt in [(50,.025),(100,.025),(200,.025),(200,.0125)]]
    assert abs(sim[3]['magnitude']/200-a['rate'])<.001
    data=dict(scans=scans,force=force,expected=F,sim=sim,gaussian=[gauss(1,2),gauss(2,2)])
    rings=[]
    for N in [36,37,40,144]:
        k0=2*pi*4/N
        m=min(range(N//2+1),key=lambda l:abs(nu(1,l*k0,4)+nu(2,l*k0,4)-nu(3,0,4)))
        det=nu(1,m*k0,4)+nu(2,m*k0,4)-nu(3,0,4)
        rings.append(dict(N=N,mode=m,detuning=det,magnitude=driven(1,2,4,m*k0,200,.025)))
    data['rings']=rings
    print(rings)
    print([(x['n'],x['count'],x['rows'][1]['k']) for x in scans],a,force,F,sim,data['gaussian'])
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
