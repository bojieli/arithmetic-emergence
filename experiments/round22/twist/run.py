"""Rephase the mixed derivative and compare finite rings with open chains."""
from math import pi,sin,cos,atan,hypot,remainder
from cmath import exp
import json
from pathlib import Path
rho=.5
def test(n,r,L):
    h=1/n; N=L*n
    B=2*pi*r/12
    J=sin(B*h*h)/(h*h)
    C=4*sin(B*h*h/2)**2/h**4
    a=rho*h*J
    theta=atan(a); R=hypot(1,a)
    floor=1+C-2*(rho*J)**2/(1+R)
    def lam(q):return 1+C+4*sin(q/2)**2/h**2+2*a*sin(q)/h**2
    def diag(q):return floor+4*R*sin(q/2)**2/h**2
    def apply(v,ring):
        def f(i):return v[i%N] if ring or 0<=i<N else 0
        return [(1+C)*x+((2*x-f(i+1)-f(i-1))-1j*a*(f(i+1)-f(i-1)))/h**2 for i,x in enumerate(v)]
    worst=0.
    for j in (1,2,4):
        for ring in (0,1):
            q=2*pi*j/N if ring else pi*j/(N+1)
            v=[exp(1j*q*i) if ring else exp(-1j*i*theta)*sin(q*(i+1)) for i in range(N)]
            eigen=lam(q) if ring else diag(q)
            worst=max(worst,max(abs(x-eigen*y) for x,y in zip(apply(v,ring),v)))
    assert worst<1e-7
    loop=remainder(N*theta,2*pi)
    gap=min(lam(2*pi*j/N) for j in range(-N//2,N//2+1))-floor
    assert abs(gap-4*R*sin(loop/(2*N))**2/h**2)<1e-10
    # At the continuum minimum the two directions have equal group speed magnitudes.
    return dict(n=n,r=r,L=L,phase=N*theta,loop_penalty=gap,limit=remainder(rho*B*L,2*pi)**2/L**2,
        bottom=floor,continuum_bottom=1+(1-rho**2)*B**2,stiffness=R,residual=worst,
        split=lam(h)-lam(-h),shifted_split=lam(h-theta)-lam(-h-theta))
out=[test(n,r,L) for n in (2,4,8,16,32,64,128) for r in (0,1,2,3) for L in (6,12,24)]
assert max(abs(row['shifted_split']) for row in out)<1e-10
for row in out:
    if row['n']==128 and row['r']==1:print(row)
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
