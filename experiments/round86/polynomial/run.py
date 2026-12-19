from math import pi,cos,prod,log,acos,sqrt,fsum
from pathlib import Path
import json
from itertools import permutations

h=.19671567867310397
A=84.7944954564049
B=A*(1-h*h*(16-.2*log(A)))
x0=2-h*h*(.8-.2*log(A));y0=2-h*h*(.8-.2*log(B))
c=sqrt(1.01*(x0+y0)*(x0*y0-2)/8)
def theory(length,b,p):
    k=2*pi/length
    v=[k*s/p for s in {1:(1,0,0),5:(3,4,0),3:(1,2,2)}[p]]
    l=0.
    for m,t in zip([(3,3,1),(4,1,0),(4,2,1)],[293/1245,41/498,1699/2490]):
        l+=7.5*t*sum(1-prod(cos(.2*i*z) for i,z in zip(combo,v)) for combo in permutations(m))/6
    g=b*(.04096586345381526-.00329017182911)/(1.01*1.01)
    l=l+g*l*l*(1-l/15)**2*(1-2*l/15)
    x=x0-h*h*l;y=y0-h*h*l
    t=(x*x-1)*(y*y-1)-2*x*y+1
    return acos(t/2)/(4*k*h)
def measure(length,y):
    middle=y[1:-1]
    co=fsum((a+b)*v for a,b,v in zip(y,y[2:],middle))/(2*fsum(v*v for v in middle))
    return acos(co)/(4*h*(2*pi/length))
paths={}
for line in Path('waves.txt').read_text().splitlines():
    m,b,e,p,n,y=line.split()
    v=paths.setdefault((int(m),int(b),float(e),int(p)),[])
    assert int(n)==4*len(v)
    v.append(float(y))
assert len(paths)==36
rows=[]
for b in [0,1,2]:
    prev=None
    for m in (8,16,32,64):
        values=[]
        for p in (1,5,3):
            data=paths[m,b,1e-5,p]
            assert len(data)==1+round(m/h) and abs(data[0]-1e-5)<1e-12
            measured=measure(m,data)
            predicted=theory(m,b,p)
            values.append(dict(p=p,measured=measured,predicted=predicted,error=measured-predicted))
        v=[w['measured'] for w in values]
        z=dict(m=m,b=b,speeds=values,spread=max(v)-min(v),axis=1-v[0]/c,maximum=max(abs(w['error']) for w in values))
        if prev:z.update(ratio=prev['axis']/z['axis'])
        print(b,m,z['spread'],z['axis'],z['maximum'],z.get('ratio'))
        rows.append(z);prev=z
Path('results.json').write_text(json.dumps(dict(c=c,rows=rows),indent=1)+'\n')
