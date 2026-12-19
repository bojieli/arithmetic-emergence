from math import pi,cos,prod,log,acos,sqrt,fsum
from pathlib import Path
import json
h=.19671567867310397
A=84.7944954564049
B=A*(1-h*h*(16-.2*log(A)))
x0=2-h*h*(.8-.2*log(A));y0=2-h*h*(.8-.2*log(B))
c=sqrt(1.01*(x0+y0)*(x0*y0-2)/8)
def theory(length,b,p):
    k=2*pi/length
    q=1.0004/(12+8/75)*b/2
    w=.25+25*q/9;a=1-37*q/9
    v=[k*s/p for s in {1:(1,0,0),5:(3,4,0),3:(1,2,2)}[p]]
    l=2*w*sum(1-cos(.2*z) for z in v)+2*a*sum(1-cos(z) for z in v)+8*q*(1-prod(cos(z) for z in v))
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
assert len(paths)==96
rows=[]
print('limit',c)
for e in (1e-4,1e-3):
    for b in (0,1,2,4):
        old=None
        for m in (8,16,32,64):
            values=[]
            for p in (1,5,3):
                data=paths[m,b,e,p]
                assert len(data)==1+round(m/h) and abs(data[0]-e)<1e-12
                measured=measure(m,data)
                predicted=theory(m,b,p)
                values.append(dict(p=p,measured=measured,predicted=predicted,error=measured-predicted))
            v=[w['measured'] for w in values]
            z=dict(m=m,b=b,e=e,speeds=values,spread=max(v)-min(v),axis=c-v[0],body_minus_axis=v[2]-v[0],maximum=max(abs(w['error']) for w in values))
            if old:z.update(spread_ratio=old['spread']/z['spread'],axis_ratio=old['axis']/z['axis'])
            print(e,b,m,*['%.6g'%z.get(key,0) for key in ('maximum','spread','spread_ratio','axis_ratio')])
            rows.append(z);old=z
Path('results.json').write_text(json.dumps(dict(c=c,rows=rows),indent=1)+'\n')
