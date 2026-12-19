"""Independent signed centered finite-field check of temporal scattering factors."""
from pathlib import Path
import math,cmath,json
P=Path(__file__).parent
A,B=84.79318771573914,35.209983648649875
eta=1+.04*(-.8+.2*math.log(A))
profile=[2*y/(1+eta) for y in [1,eta,eta,1]]
def coeff(l,n):
    return 2+.04*(.2*math.log([A,B,B,A][n%4])-.8-l)
def launch(l):
    def go(a,b):
        for n in range(4):a,b=coeff(l,n)*a-b,a
        return a,b
    x,y=go(1,0);z,t=go(0,1)
    q=cmath.exp(-1j*math.acos((x+t)/2))
    return q,(q-x)/z
def check(i,j,n):
    a,p=launch(i);b,q=launch(j)
    def response(step):
        u,v,r,s=0j,0j,1.,q
        for k in range(n):
            X=.04*step*profile[k%4]
            u,v,r,s=coeff(i,k)*u-v+X*r,u,coeff(j,k)*r-s+X*u,r
        return (u*p.conjugate()-v)/(-2j*p.imag*a**(n//4))
    d=1e-7
    measured=(response(d)-response(-d))/(2*d)
    u,v,r,s=1.,p,1.,q
    t=0.
    for k in range(4):
        t+=u.conjugate()*r*profile[k]
        u,v,r,s=coeff(i,k)*u-v,u,coeff(j,k)*r-s,r
    ratio=a.conjugate()*b
    blocks=n//4
    predicted=1j*.04*t/(2*p.imag)*(blocks if i==j else (1-ratio**blocks)/(1-ratio))
    return abs(measured/predicted-1)
e=[check(i,j,n) for i,j in [(.013,.013),(.0034,.0038),(.0051,.0034)] for n in (1280,2560)]
print('two-channel checks',e)
assert max(e)<1.e-5
data=json.loads((P/'results.json').read_text())
for k in ('phase','momentum','displacement'):
    print(k,'max path deviation',max(abs(a[k]/a['ray_'+k]-1) for row in data[:12] for a in row['trace']))
for row in data[12:]:print(row['case'],row['delta'])
