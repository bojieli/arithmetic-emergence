from pathlib import Path
from math import *
import json,cmath
def spectrum(p,k):
    q=p//gcd(p,k)
    v=[1.]*q
    D=[4-2*cos(tau*k*i/p) for i in range(q)]
    for _ in range(30000):
        a=[D[i]*v[i]-v[(i+1)%q]-v[i-1] for i in range(q)]
        gap=sum(x*y for x,y in zip(v,a))/sum(x*x for x in v)
        err=sqrt(sum((x*gap-y)**2 for x,y in zip(v,a)))
        if err<1e-12:break
        v=[x-y/8 for x,y in zip(v,a)]
        m=max(v);v=[x/m for x in v]
    assert err<1e-12
    return gap
def freq(l,k):return sqrt((l+4*sin(k/2)**2)*(l+4*sin(k/2)**2+2))
def params(l,beta):
    speed=beta*sqrt(2)
    lo=0;hi=pi/2
    for _ in range(64):
        k=(lo+hi)/2
        if 2*sin(k)*(l+1+4*sin(k/2)**2)/freq(l,k)<speed:lo=k
        else:hi=k
    return k,(freq(l,k)-speed*k)/freq(l,0)
def packet(l,beta,width,N):
    k,rate=params(l,beta)
    m0=round(k*N/tau)
    M=ceil(7*N/(width*tau))
    waves=[]
    for j in range(m0-M,m0+M+1):
        q=tau*j/N
        waves.append((q,exp(-.5*((q-k)*width)**2),freq(l,q)))
    # For analytic envelope u_j, sum_j conj(u_j) u_j exp(i*2pi*j/N)
    # equals N sum_l conj(A_{l+1}) A_l by exact discrete orthogonality.
    positions=[];angles=[];spread=[]
    for t in range(101):
        z=[a*cmath.exp(-1j*w*t) for q,a,w in waves]
        C=sum(x*y.conjugate() for x,y in zip(z,z[1:]))/sum(abs(x)**2 for x in z)
        C2=sum(a*b.conjugate() for a,b in zip(z,z[2:]))
        x=(4*cmath.phase(C)-.5*cmath.phase(C2))*N/(3*tau)
        positions.append(x);spread.append(sqrt(-2*log(abs(C)))*N/tau)
        amp=sum(a*cmath.exp(1j*q*x) for (q,_,_),a in zip(waves,z))
        u=cmath.phase(amp)
        angles.append(u if not angles else angles[-1]+remainder(u-angles[-1],tau))
    assert max(abs(x-y) for x,y in zip(angles,angles[1:]))<pi-.1
    return dict(width=width,N=N,speed=positions[-1]/100,observed=-angles[-1]/(100*freq(l,0)),rms_initial=spread[0],rms_final=spread[-1])
rows=[]
for p in [12,24,48,96,192]:
    for m in (range(1,7) if p==12 else [1]):
        l=spectrum(p,m)
        for beta in [.2,.4,.6]:
            k,rate=params(l,beta)
            d=dict(p=p,m=m,lam=l,rest=freq(l,0),beta=beta,k=k,rate=rate,special=sqrt(1-beta**2),small_speed_squared=2*(l+1))
            if p==12:
                runs=[packet(l,beta,w,n) for w,n in [(12,2048),(48,2048),(48,4096)]]
                assert abs(runs[-1]['observed']-runs[-2]['observed'])<1e-10
                assert abs(runs[-1]['observed']-rate)<.001
                d['runs']=runs
            rows.append(d)
            if beta==.6:print(p,m,l,rate,d.get('runs',[{}])[-1].get('observed'))
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
