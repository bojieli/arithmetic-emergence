"""Positive hop selection tests. Standard library Python 3."""
from math import sin,cos,pi,sqrt
from pathlib import Path
import json

def hops(n,name):
    # (base displacement, internal displacement, physical rate)
    if name=='separable':return [(1,0,n*n),(0,1,n**4)]
    if name=='long_base':return [(n,0,1),(0,1,n**4)]
    m=1 if name.startswith('short') else n
    rate=n*n-1/(n*n)
    w=n**4-rate*m*m
    assert w>=1
    plain=[(1,0,1/(n*n)),(0,1,w)]
    if name.endswith('even'):return plain+[(1,m,rate/2),(1,-m,rate/2)]
    return plain+[(1,m,rate)]

def omega2(H,n,r,k):
    return 1+sum(4*a*sin((d*k/n+m*2*pi*r/(12*n*n))/2)**2 for d,m,a in H)

def main():
    names=('separable','short_even','short_odd','growing_even','growing_odd','long_base')
    out={};total=0
    for name in names:
        rows=[]
        for n in (2,4,8,16,32,64,128):
            H=hops(n,name)
            assert abs(sum(a*d*d for d,m,a in H)/n**2-1)<1e-13
            assert abs(sum(a*m*m for d,m,a in H)/n**4-1)<1e-13
            delta=max(abs(d)/n for d,m,a in H)
            eta=max(abs(m)/n**2 for d,m,a in H)
            for r in range(-6,7):
                B=2*pi*r/12
                g=omega2(H,n,r,0)-1
                assert -1e-12<=B*B-g<=B**4*eta**2/12+1e-12
                for i in range(-24,25):
                    k=i/8
                    x=omega2(H,n,r,k)
                    y=omega2(H,n,r,-k)
                    z=omega2(H,n,0,k)
                    v=sum(a*d/n*sin(d*k/n+m*B/n**2) for d,m,a in H)/sqrt(x)
                    assert abs(v)<=1+1e-12
                    assert -1e-12<=k*k+1-z<=k**4*delta**2/12+1e-12
                    assert -1e-12<=g+z-(x+y)/2<=g*k*k*delta**2/2+1e-12
                    if not name.endswith('odd'):assert abs(x-y)<1e-12
                    if name.startswith('short'):assert abs(x-y)/2<=2*abs(B*k)/n+1e-12
                    total+=1
            x=omega2(H,n,1,1);y=omega2(H,n,1,-1)
            z=omega2(H,n,0,1);g=omega2(H,n,1,0)-1
            rows.append(dict(n=n,gap2=g,increment=x-1-g,directional=(x-y)/4,
                 reflection_bound_ratio=(g+z-(x+y)/2)/(g*delta**2/2)))
        out[name]=rows
        print(name,rows[-1])
    assert out['growing_even'][-1]['reflection_bound_ratio']>.99998
    assert abs(out['growing_odd'][-1]['directional']-pi/6)<1e-5
    out['total']=total
    print(total)
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
