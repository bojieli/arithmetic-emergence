"""Distinguish the parity channels of the leading pair force."""
from pathlib import Path
from math import pi,sqrt,erfc
from itertools import product
import json,random
def parameters(alpha=.1,L=12):
    k=2*pi/L;w=sqrt(1+3*alpha+k*k)
    e=w*w+alpha/2;s=(k*k-alpha/2)/e;j=w*k/e
    return (1+(1+2*s)**2/3)*.75,3*j*j,k*k/(w*w)
signs=list(product([1,-1],repeat=2))
def decompose(y):
    return [sum(v*t for v,t in zip(y,col))/4 for col in ([1]*4,[a for a,b in signs],[b for a,b in signs],[a*b for a,b in signs])]
def force(a,b,gravity,charge,scalar):
    # Direct tensor contraction. Time sign a, circle sign b.
    k=2*pi/12; w=sqrt(1.3+k*k)
    E=w*w+.05;S=k*k-.05;J=w*k
    G=1.5*(E*E+S*S-2*J*J*a*b-(E-S)**2/3)/E**2
    return (G if gravity else 1)-charge*a+scalar*b*k*k/(w*w)
G,H,r=parameters()
tests=[]
for grav in (0,1):
 for g in (0.,1.,H/r,10.,100.):
    v=[force(a,b,grav,g,g) for a,b in signs]
    co=decompose(v)
    assert max(abs(x-y) for x,y in zip(co,[G if grav else 1,-g,g*r,-H if grav else 0]))<1e-12
    tests.append(dict(grav=grav,g=g,y=v,components=co,one_flip=(v[0]-v[1])/2))
print(tests[7])
random.seed(1613)
rows=[]
for g in (H/r,10,100):
 for noise in (.01,.03,.1):
    count=0;N=4000
    sd=noise*g
    for i in range(N):
        v=[force(a,b,i%2,g,g)+random.gauss(0,sd) for a,b in signs]
        count+=int(decompose(v)[-1]<-H/2)==(i%2)
    exact=1-erfc(H/(sd*sqrt(2)))/2
    assert abs(exact-count/N)<.035
    rows.append(dict(g=g,noise=noise,correct=count,N=N,p=exact))
    print(g,noise,count/N,exact)
Path('results.json').write_text(json.dumps(dict(signs=signs,G=G,H=H,r=r,tests=tests,noise=rows),indent=2)+'\n')
# Source (c,d), target (a,b). Only the electric coefficient is miscalibrated.
sysrows=[]
for g in (1,10,100,1000):
 for model in ('target','pair'):
    delta=H/g
    samples=[]
    for c,d in signs:
        for a,b in signs:
            leakage=b if model=='target' else b*d
            y=force(a*c,b*d,False,g,g)-g*a*c*delta*leakage
            samples.append((a*b*c*d)*y)
    four=sum(samples[:4])/4
    sixteen=sum(samples)/16
    assert abs(four+H)<1e-12
    assert abs(sixteen+(H if model=='pair' else 0))<1e-12
    sysrows.append(dict(g=g,model=model,delta=delta,four=four,sixteen=sixteen))
data=json.loads(Path('results.json').read_text())
data['systematics']=sysrows
Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
