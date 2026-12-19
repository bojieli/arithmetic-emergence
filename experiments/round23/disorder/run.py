"""Static response of a disordered ring. Python 3 standard library."""
import cmath,json,math,random
from math import pi,sin,cos,atan,atan2,hypot
from pathlib import Path

def sample(N,rng,floor=0.12,weak=1.):
    t=[rng.uniform(.55,1.45) for _ in range(N)]
    t[-1]*=weak
    d=[t[i-1]+t[i]+floor*rng.uniform(.5,1.5) for i in range(N)]
    return d,t

def response(d,t,phi,alpha,lam=0.,test=False):
    # LDL elimination of 1..N-1 in cyclic matrix, keeping site 0 active.
    # Diagonal pivots and couplings from row zero are updated in place.
    n=len(d)
    phase=cmath.exp(1j*phi/n)
    b=-t[0]*phase; diag=d[0]-lam; pivot=d[1]-lam
    for j in range(1,n):
        if test and pivot<=0:return False
        if j==n-1:b-=t[-1]*phase.conjugate()*cmath.exp(-1j*alpha)
        diag-=abs(b)**2/pivot
        if j<n-1:
            b=b*t[j]*phase/pivot
            pivot=d[j+1]-lam-t[j]**2/pivot
    if test:return diag>0
    assert diag>0
    return 1/diag

def ground(d,t,phi,alpha):
    lo,hi=0.,min(d)
    for _ in range(55):
        mid=(lo+hi)/2
        if response(d,t,phi,alpha,mid,True):lo=mid
        else:hi=mid
    return lo

def amplitude(d,t):
    a,b=1.,d[1]
    for i in range(2,len(d)):a,b=b,d[i]*b-t[i-1]**2*a
    return 2*math.prod(t)/b

def wrap(x):return atan2(sin(x),cos(x))

def invert(d,t,phi):
    x,y,z=[1/response(d,t,phi,alpha) for alpha in (0,pi/2,pi)]
    c=(z-x)/2;s=y-(z+x)/2
    return atan2(s,c),hypot(s,c)

def twist(n,r):
    h=1/n
    return 12*n*atan(.5*sin(2*pi*r/(12*n*n))/h)

def main():
    rng=random.Random(20261)
    errors=[0.,0.,0.];cases=0
    for n in (3,4,7,12,17,24):
        for _ in range(80):
            d,t=sample(n,rng)
            phi=rng.uniform(-pi,pi)
            estimate,b=invert(d,t,phi)
            B=amplitude(d,t)
            a=1/response(d,t,phi,0)+B*cos(phi)
            mismatch=abs(1/response(d,t,phi,.87)-(a-B*cos(phi+.87)))
            errors=[max(x,y) for x,y in zip(errors,[abs(wrap(estimate-phi)),abs(b/B-1),mismatch])]
            levels=[ground(d,t,phi,u-phi) for u in (0.,pi/2,pi)]
            assert levels[0]<levels[1]<levels[2]
            assert (ground(d,t,phi,0)<ground(d,t,phi,pi))==(cos(phi)>0)
            cases+=1
    assert max(errors)<1e-9
    parity=[]
    for n in (1,2,4,8,16):
        correct=[];wrong=[]
        for r in range(7):
            # N=12n, divide physical matrix by n^2 to normalize.
            d,t=sample(12*n,rng,floor=.5/(n*n))
            phi=twist(n,r)
            est,b=invert(d,t,phi)
            assert abs(wrap(est-phi))<1e-8
            (correct if (cos(est)<0)==(r%2==1) else wrong).append(r)
        parity.append(dict(n=n,wrong=wrong,max_phase_bias=max(abs(wrap(twist(n,r)-pi*r)) for r in range(7))))
    tests=[]
    for weak in (1.,.1,.01,.001,0.):
        scores=0;safe=0;amps=[]
        eps=.0002
        for i in range(2000):
            d,t=sample(12,rng,weak=weak)
            phi=(i%2)*pi
            x,y=[1/response(d,t,phi,j)+rng.uniform(-eps,eps) for j in [0,pi]]
            b=amplitude(d,t)
            amps.append(b)
            scores+=int((y<x)==bool(i%2))
            if b>eps:
                assert (y<x)==bool(i%2)
                safe+=1
            if weak==0:assert response(d,t,phi,0)==response(d,t,phi,pi)
        tests.append(dict(weak=weak,correct=scores,total=2000,guaranteed=safe,median_B=sorted(amps)[1000]))
    attenuation=[]
    for n in [8,16,32,64,128]:
        a=math.acosh(1+.12/2)
        b=amplitude([2.12]*n,[1.]*n)
        assert abs(b*math.sinh(n*a)/(2*math.sinh(a))-1)<1e-12
        attenuation.append(dict(N=n,B=b))
    data=dict(cases=cases,errors_angle_amplitude_relative_fourth=errors,parity=parity,noise=tests,attenuation=attenuation)
    print(data)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
