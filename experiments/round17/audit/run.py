"""Independent velocity audit. Python >=3.9, no packages."""
from math import sqrt,cos,sin,asin,pi,acos
from pathlib import Path
import json
if not __debug__:raise RuntimeError("Enable assertions")
B=pi/6
target=.6
def f(x,h,d,a):
    if a==0:return x,1.
    if x==0:return 0.,1.
    if h==0: # hd -> 3
        y=sqrt(3*x)
        return (1-a)*x+a*(2/3)*(1-cos(y)),(1-a)+a*sin(y)/y
    theta=2*asin(h*sqrt(x/12))
    return ((1-a)*x+a*12*(sin(d*theta/2)/(d*h))**2,
            1-a+a*sin(d*theta)/(d*sin(theta)))
def calc(k,b,h,d,a):
    z=2*sin(k*h/2)/h if h else k
    val,der=f(b+z*z,h,d,a)
    return sqrt(val),z*cos(k*h/2)*der/sqrt(val) if val else 1.
def bisect(lo,hi,fn):
    p=fn(lo)
    assert p*fn(hi)<0
    for _ in range(64):
        m=(lo+hi)/2
        if fn(m)*p>0:lo=m
        else:hi=m
    return .5*(lo+hi)
def test(h,d,a,fast=False):
    def w(k):return calc(k,B,h,d,a)
    if fast:
        root=bisect(1,pi/h,lambda k:w(k)[1]-target)
    else:
        for j in range(1,10001):
            if w(j/1000)[1]>target:break
        root=bisect((j-1)/1000,j/1000,lambda k:w(k)[1]-target)
    y,v=w(root)
    e=1e-5
    assert abs((w(root+e)[0]-w(root-e)[0])/(2*e)-target)<1e-6
    r=(y-v*root)/w(0)[0]
    return dict(k=root,rest=w(0)[0],velocity=v,rate=r)
def main():
    rows=[]
    for n in [3,9,27,81,243,729]:
        h=1/n
        row=dict(n=n,usual=test(h,1,0),high=test(h,1,0,True))
        for key,d in [('fixed',3),('shrink',2*int(sqrt(n))+1),('physical',3*n)]:
            r=test(h,d,.35)
            velocities=[calc(pi*i/(4096*h),0,h,d,.35)[1] for i in range(4097)]
            assert max(map(abs,velocities))<=1+1e-12
            C=pi*pi/8*((d-1)*h)**2
            for i in range(101):
                x=i/25
                y,z=f(x,h,d,.35)
                assert abs(y-x)<=C*x*x+1e-12 and abs(z-1)<=2*C*x+1e-12
            r.update(degree=d,range_bound=d*h,max_speed=max(map(abs,velocities)))
            row[key]=r
        rows.append(row)
    lim=test(0,1,.35)
    k=.5
    omega,v=calc(k,B,0,1,.35)
    ratio=(omega-k*v)/sqrt(f(B,0,1,.35)[0])
    assert abs(lim['rate']-.8)>.01 and abs(rows[-1]['physical']['rate']-lim['rate'])<1e-5
    assert abs(rows[-1]['usual']['rate']-.8)<1e-5 and abs(rows[-1]['shrink']['rate']-.8)<.001
    # A fixed polynomial with a tuned ultraviolet rest frequency.
    gap=4-2*sqrt(2)
    rest=[]
    for row in rows:
        h=1/row['n']
        def freq(k):
            t=gap+4*sin(k*h/2)**2
            return sqrt(t*((1-t/gap)/h)**2+(t/gap)**2)
        assert freq(0)==1
        rest.append(dict(n=row['n'],omega0=freq(0),omega1=freq(1)))
    data=dict(B=B,velocity=target,reference_rate=sqrt(1-target**2),physical_limit=lim,
              fixed_k=dict(k=k,v=v,rate=ratio,relativistic=sqrt(1-v*v)),rows=rows,
              high_branch_hk=2*acos(target),ultraviolet=rest)
    Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(lim,data['fixed_k'],rest[-1])
    for x in rows:print(x['n'],*(round(x[key]['rate'],8) for key in ['usual','high','fixed','shrink','physical']))
if __name__=='__main__':main()
