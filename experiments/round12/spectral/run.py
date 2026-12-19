"""Heat trace of the positive bridge Laplacian on an infinite base."""
import subprocess, os, tempfile, json
from pathlib import Path
from math import pi,cosh,sinh,sqrt,exp,log2,fsum,comb
from collections import defaultdict
root=Path(__file__).resolve().parent
def R(x):
    return 1+2*fsum(1/cosh(pi*j/(2*x))**2 for j in range(1,1+int(18*x)))
def predicted(x):
    return 5+2*log2(R(x)/R(2*x))
lo,hi=.5,1.
for _ in range(55):
    mid=(lo+hi)/2
    if predicted(mid)>4:lo=mid
    else:hi=mid
ratio=(lo+hi)/2
with tempfile.TemporaryDirectory() as folder:
    exe=Path(folder)/'heat'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',root/'heat.cpp','-o',exe],check=True)
    out=subprocess.check_output([exe,repr(ratio)],text=True)
main={}
check=[]
midpoint={}
for line in out.splitlines():
    t,p,m,k,w,neutral,h,e,g1,tol=map(float,line.split())
    p=int(p)
    row=dict(t=t,p=p,degree=int(m),computed_sectors=int(k),heat=h,area_return=h/w**3,
             phase=g1,omitted=e,polynomial_bound=tol)
    assert abs(neutral/w**2-1)<1e-10
    if not t.is_integer():
        if t==ratio*p or t==2*ratio*p:
            midpoint[p,t]=h
        continue
    if (p,t) in main:
        row['rel_change']=abs(h/main[p,t]['heat']-1)
        check.append(row)
    else:
        main[p,t]=row
        if t>=p/16 and t<=2*p:
            row['limit_normalized_heat']=R(t/p)
            row['normalized_heat']=32*sqrt(pi)*t**2.5*h
            if p>=2:
                row['limit_phase']=(2*pi*t/p)/sinh(2*pi*t/p)
for (p,t),r in main.items():
    if (p,2*t) in main:
        r['dimension']=2*log2(r['heat']/main[p,2*t]['heat'])
        if t>=p/16 and t<=p:r['limit_dimension']=predicted(t/p)
def direct():
    # Independent integer walk counts on the planar graph, area retained modulo 8.
    dist={(0,0,0):1}
    w0=0.
    xy={p:0. for p in (1,2,4,8)}
    weight=exp(-8.)
    for n in range(49):
        for p in xy:
            xy[p]+=weight*sum(dist.get((0,0,k),0) for k in range(0,8,p))
        if n%2==0:w0+=exp(4)*weight*comb(n,n//2)
        weight*=2/(n+1)
        if n==48:break
        new=defaultdict(int)
        for (x,y,z),cnt in dist.items():
            new[x+1,y,z]+=cnt
            new[x-1,y,z]+=cnt
            new[x,y+1,(z+x)%8]+=cnt
            new[x,y-1,(z-x)%8]+=cnt
        dist=new
    return {p:dict(heat=q*w0,rel_change=abs(q*w0/main[p,2]['heat']-1)) for p,q in xy.items()}
tests=direct()
cross=[dict(p=p,t=p*ratio,dimension=2*log2(midpoint[p,p*ratio]/midpoint[p,2*p*ratio])) for p in (32,128,512,1024)]
print('scale',ratio,4*pi*ratio,cross)
print('direct',tests)
print('refinement',len(check),max(r['rel_change'] for r in check))
for p in (32,128,512,1024):
    r=main[p,p//2]
    print(p,r)
assert len(check)==54 and max(r['rel_change'] for r in check)<1e-10
assert max(r['rel_change'] for r in tests.values())<1e-11
assert abs(cross[-1]['dimension']-4)<.005
assert all(r['omitted']<1e-12*r['heat'] for r in main.values())
assert abs(main[1024,128]['dimension']-5)<.01
assert abs(main[32,64]['dimension']-3)<.01
(root/'results.json').write_text(json.dumps(dict(scan=list(main.values()),refinement=check,walk=tests,ratio=ratio,scaled_gap=4*pi*ratio,midpoint=cross),indent=2)+'\n')
