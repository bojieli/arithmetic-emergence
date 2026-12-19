from math import pi,tau,sqrt,hypot,log,cos,sin,fsum
from cmath import exp
from pathlib import Path
import json
K0=.20890894205034952
C=12*(1+K0)
A=84.79318771573914;B=35.209983648649875
r=1+.04*(.2*log(A)-.8)
z=((1+1/r)/2)**2*(1+r*r)/2
c2=z*(1+K0);speed=sqrt(c2);mass=sqrt(z*K0*(5-sqrt(5))/2)
def config(d,L,k,g,M=None,T=60,aniso=False,cadence=.4):
    e=1/d;h=.2*e;M=M if M else round(.30*L)
    s,mu,sx,mx=(.20,.90,.30,.65) if aniso else (.40,.75,.40,.75)
    alpha=.90
    group=c2*k/hypot(mass,speed*k);drift=c2*k/alpha
    slope=30*(group-c2*k/hypot(mu,speed*k))
    p=[tau*j/L for j in range(-M,M+1)]
    w=[exp(-.5*((x-k)/s)**2).real for x in p]
    x0=-slope-30*c2*fsum(b*x/hypot(mu,speed*x) for b,x in zip(w,p))/fsum(w)
    return dict(d=d,period=L,m=round(L/h),h=h,M=M,carrier=k,gamma=g,K=K0*e*e,H=1+K0-K0*e*e,
         amplitude=.4,width=s,mu=mu,sx=sx,mx=mx,cadence=cadence,alpha=alpha,c=speed,c2=c2,mass=mass,nominal=group,drift=drift,
         slope=slope,origin=x0,T=T,steps=round(T/h),spacing=round(cadence/h))
def jobs(j):
    if j in (9,10,11):
        return {f'h{j}k{int(1000*k)}g{int(g*1000)}':config(2 if j==9 else 8,120,k,g,24,60 if j==9 else 32,True,.1 if j==11 else .4)
                for g in ((0.,.001,.032) if j==9 else (0.,)) for k in (0.,.10,.125,.20,.15)}
    specs=[(2,90,27),(2,120,36),(1,60,18),(2,60,18),(4,60,18),(2,120,24),(1,30,6),(1,10,2),(2,10,2)]
    d,L,M=specs[j]
    return {f'h{j}k{int(10*k)}g{int(g*1000)}':config(d,L,k,g,M,60 if j<6 else (4 if j!=8 else .8))
           for g in (0.,.001,.032) for k in (0.,.1)}
def sequence(c):
    return [c[k] for k in 'd period M carrier gamma steps spacing amplitude width mu alpha c2 slope nominal drift origin sx mx'.split()]
if __name__=='__main__':
    for j in range(7):
        c=list(jobs(j).values())[1]
        print(j,c['m'],c['nominal'],c['drift'],c['origin'],round(c['m']**3*74/2**30,1))
