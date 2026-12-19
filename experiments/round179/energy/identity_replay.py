"""Independent standard-library replay. Needs no other files or hardware."""
from math import acos,sin,cos,tau,log,sqrt,fsum
import cmath,json
f=[.2*log(x)-.8 for x in (84.79318771573914,35.209983648649875,35.209983648649875,84.79318771573914)]
C=12*(1+.20890894205034952)
def trace_poly():
    # For four transfer factors with coefficients r_j, trace is
    # prod(r_j) - sum(r_j r_{j+1}) + 2, indices cyclic.
    r=[2+.04*x for x in f]
    p=[1.]
    for x in r:
        p=[x*a-.04*b for a,b in zip(p+[0.],[0.]+p)]
    p[0]+=2-fsum(x*y for x,y in zip(r,r[1:]+r[:1]))
    p[1]+=.08*fsum(r)
    p[2]-=4*.04*.04
    return p
poly=trace_poly()
def trace(l):return fsum(a*l**i for i,a in enumerate(poly))
def derivative(l):return fsum(i*poly[i]*l**(i-1) for i in range(1,len(poly)))
def solve(theta):
    t=2*cos(theta)
    lo,hi=0.,C
    assert trace(lo)>t>trace(hi)
    for _ in range(68):
        mid=.5*(lo+hi)
        if trace(mid)>t:lo=mid
        else:hi=mid
    return .5*(lo+hi)
def recurrence(l,x,p,j):return (2+.04*(f[j%4]-l))*x-p,x
def solution(l):
    a,b=1.,0.;c,d=0.,1.
    for t in range(4):
        a,b=recurrence(l,a,b,t)
        c,d=recurrence(l,c,d,t)
    theta=acos((a+d)/2)
    prev=(cmath.exp(-1j*theta)-a)/c
    assert prev.imag>0
    return theta,prev
def point(l):
    theta,z=solution(l)
    x,p=1.,z
    m=0
    for t in range(4):
        m+=abs(x)**2/4
        x,p=recurrence(l,x,p,t)
    measured=.16*l*m/(theta*z.imag)
    predicted=-l*derivative(l)/(theta*sin(theta))
    return abs(measured-predicted)
def long_packet():
    # Tune several abstract eigenvalues to commensurate periods by bisection.
    # Evolve both real time slices directly instead of averaging modal formulas.
    D=2048;n=4;h=.2/n
    rows=[]
    for i,k in enumerate((16,83,189,357,601,812,960)):
        theta=tau*k/D;l=solve(theta)
        _,z=solution(l)
        pos=1./sqrt(1+i)
        neg=[0.,1.,.4,.7,1.,0.,1.][i]*pos*cmath.exp(1j*i*.53)
        x=pos+neg;p=z*pos+z.conjugate()*neg
        x0=x;p0=p
        values=[]
        for t in range(4*D):
            values.append(l*abs(x)**2)
            x,p=recurrence(l,x,p,t)
        energy=theta*z.imag/(4*h*h)*(abs(pos)**2+abs(neg)**2)
        ratio=-l*derivative(l)/(theta*sin(theta))
        spatial=fsum(values)/len(values)
        rows.append(dict(k=k,lam=l,balanced=abs(abs(pos)-abs(neg))<1.e-12,ratio=ratio,
             end=max(abs(x-x0),abs(p-p0)),energy=energy,scaled=n*n*spatial,error=abs(n*n*spatial/energy-ratio)))
    expected=fsum(r['energy']*r['ratio'] for r in rows)/fsum(r['energy'] for r in rows)
    actual=fsum(r['scaled'] for r in rows)/fsum(r['energy'] for r in rows)
    return dict(rows=rows,packet_error=abs(expected-actual),predicted=expected,measured=actual)
def main():
    worst=max(point(C*j/10000) for j in range(1,10001))
    data=long_packet()
    z=dict(trace=poly,slope=(-poly[1])/12+poly[2]/poly[1],grid_max_error=worst,**data)
    assert worst<1.e-9 and z['packet_error']<1.e-9
    assert max(r['error'] for r in z['rows'])<1.e-9
    assert max(r['end'] for r in z['rows'])<1.e-8
    assert sum(r['balanced'] for r in z['rows'])==3
    print(json.dumps(z,indent=2,allow_nan=False))
if __name__=='__main__':main()
