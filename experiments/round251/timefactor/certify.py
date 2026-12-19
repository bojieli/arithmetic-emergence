"""Rational inequalities used in the analytic proof. Standard Python."""
from fractions import Fraction as F
import json

def log_bounds(x):
    # x>=1. Use 49 atanh terms and a geometric upper bound.
    z=(x-1)/(x+1)
    n=49
    a=sum(2*z**(2*j+1)/(2*j+1) for j in range(n))
    return a,a+2*z**(2*n+1)/((2*n+1)*(1-z*z))
A=F("84.79318771573914")
L=12*(1+F(".20890894205034952"))
rl=F("1.00352172164824106")
rh=F("1.00352172164824108")
for a,b in zip(log_bounds(F(2)),log_bounds(A/64)):
    assert rl<1+(6*a+b-4)/125<rh
ul,uh=1+rl,1+rh
vl,vh=1+1/rh,1+1/rl
dl,dh=ul-vh,uh-vl

def W(x):
    return (ul-x/25)*(vl-x/25)-2,(uh-x/25)*(vh-x/25)-2
def lower(x):
    u,v=ul-x/25,vl-x/25
    return u*v*v-(uh+vh-2*x/25),u*u*v-(uh+vh-2*x/25)
lo,hi=F('14.582614311965'),F('14.582614311967')
assert W(lo)[0]>dh>dl>W(hi)[1]>0
assert vl-hi/25>F('1.41')
assert lower(hi)[0]>F('.0029')
assert lower(L)[0]>F('.015091') and lower(L)[1]>F('.029263')
assert W(L)[0]**2-dh**2>F('.0001945668')
Ymax=1-(W(L)[0]**2-dh**2)/4
assert Ymax<F('.999951359')
R=F('14.567')
assert R/25<(ul+vl)/4
assert W(R)[0]**2-dh**2>F('.000025')
assert lower(R)[0]>F('.005')
ys=F('.999994')
# For spatial disk |f|<=3/sqrt(1-Y(R)), for temporal disk <=pi/(2 sqrt(1-ys)).
assert (4*3/F('.005'))**2 < 10**12*F('.000025')/4
assert (4*F(11,7)/F('.0029'))**2 < 10**12*(1-ys)
def check(rho,end,rad,m,n):
    assert end*(2+rho+1/rho)/4<rad
    def err(M,d):
        b=2*M/(rho**d*(rho-1))
        assert b<F(1,10**6)
        return [d,float(b)]
    return dict(rho=float(rho),N=err(1000,m),N2=err(10**6,n))
out=dict(spatial=check(F('1.137'),L,R,183,237),temporal=check(F('1.013'),Ymax,ys,1995,2530),
         r_bounds=[str(rl),str(rh)],upper_edge=str(L),branch=[str(lo),str(hi)])
print(json.dumps(out,indent=2))
