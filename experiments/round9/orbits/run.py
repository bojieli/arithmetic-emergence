"""Apsidal advance at fixed circumferential turning radii. Python standard library."""
from decimal import Decimal as D, getcontext
import json, math
from pathlib import Path
getcontext().prec=48
def metric(model,u):
    # Return N^-2, sqrt(g_RR), using areal radius R and u=1/R.
    if model=='GR':
        f=1/(1-2*u)
        return f,f.sqrt()
    if model=='clock':
        return (2*u).exp(),D(1)
    q=u
    for _ in range(14):
        q-=(q-u*q.exp())/(1-u*q.exp())
        if abs(q-u*q.exp())<D('1e-44'):break
    assert abs(q-u*q.exp())<D('1e-44')
    return (2*q).exp(),1/(1-q)
def advance(model,p,e,n):
    lo,hi=(1-e)/p,(1+e)/p
    f0,f1=metric(model,lo)[0],metric(model,hi)[0]
    k=(f1-f0)/(hi**2-lo**2)
    invE2=f0-k*lo**2
    assert invE2>1 and k>0
    v=[]
    for i in range(n):
        c=D(math.cos(math.pi*(i+.5)/n))
        u=(1+e*c)/p
        f,b=metric(model,u)
        quotient=(f-invE2-k*u**2)/((u-lo)*(hi-u))
        v.append(float(b*(k/quotient).sqrt()-1))
    return math.fsum(v)/n
rows=[]
for p in (20,100,1000,10000,100000):
    for ecc in ('0.1','0.4','0.8'):
        e=D(ecc)
        for model in ('clock','both','GR'):
            a=advance(model,p,e,128)
            delta=abs(a-advance(model,p,e,64))
            assert delta<1e-14
            c1,c2={'clock':(1,1.5),'both':(3,14.5+float(e)**2),'GR':(3,13.5+.75*float(e)**2)}[model]
            if model=='GR':
                control=math.fsum((1-(6+2*float(e)*math.cos(math.pi*(i+.5)/128))/p)**(-.5)-1 for i in range(128))/128
                assert abs(a-control)<2e-15
            second=(a*p-c1)*p
            if p==100000: assert abs(second-c2)<.002
            rows.append(dict(p=p,e=float(e),model=model,radians=2*math.pi*a,first=c1,second=c2,estimated_second=second,grid_difference=delta))
            if ecc=='0.4': print(rows[-1])
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
