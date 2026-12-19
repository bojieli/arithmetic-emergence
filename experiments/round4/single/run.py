"""Exact rational certificate and floating-point checks. Standard Python 3 only."""
from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path
import json, math

def series(c,order=14):
    f={(0,0,0):1}
    for j in range(1,order+1):
        h=defaultdict(int)
        for (x,y,z),v in f.items():
            for p in ((x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)):
                h[p]-=c.denominator*v
        h[0,0,0]=c.numerator**j
        f=h
    scale=f.pop((0,0,0))
    n2=Q(sum(v*v for v in f.values()),scale**2)
    r=-Q(4*f[1,0,0],scale)
    err=2/(c-4)*(4/c)**order
    return dict(c=c,n2=n2,r=r,err=err,scale=scale,f=f)

a,d,e=series(Q(8)),series(Q('6.63')),series(Q('6.67'))
def dot(s,t):
    return Q(sum(v*t['f'][p] for p,v in s['f'].items()),s['scale']*t['scale'])
def less_norm(s,k):
    return s['err']<k and s['n2']<(k-s['err'])**2
assert less_norm(a,Q('.271')) and less_norm(d,Q('.341'))
assert d['r']-2*d['err']>Q('.63') and e['r']+2*e['err']<Q('.67')
assert abs(2-a['r']-Q('1.474'))+2*a['err']<Q('.0001')
assert dot(e,a)>Q('.090')
assert dot(d,a)+Q('.341')*a['err']+Q('.271')*d['err']<Q('.092')
assert Q('.341')**2/(1+Q('.341')**2)<Q('.324')**2
assert Q('1.469')/Q('1.4741')>Q('.996') and Q('1.479')/Q('1.4739')<Q('1.004')
assert Q('.048')**2+(Q('1.004')*Q('.271')/2)**2<Q('.145')**2
assert Q('1.004')*Q('1.092')/2-Q('.545')<Q('.0035')
assert Q('.546')-Q('.996')*Q('1.09')/2<Q('.0035')
assert Q('1.74')**2*(16-Q('10.67'))>16
assert Q('1.415')**2>2
assert Q('.324')*Q('1.415')*Q('.145')+Q('1.74')*Q('.0035')<Q('.073')
assert Q('1.415')*Q('.145')+Q('1.74')*Q('.0035')<Q('.212')
assert Q('1.004')*Q('.271')/2+Q('.212')/2<Q('.25')
assert Q('1.004')/32+Q('.212')*Q('.708')<Q('.25')
certificate=dict(order=14,series=[{k:str(v) for k,v in s.items() if k!='f'} for s in (a,d,e)],
                 mixed_lower=str(dot(e,a)),mixed_upper_truncated=str(dot(d,a)))
def launch(n,b,D,ticks=384):
    def idx(x,y,z):
        return (x%n*n+y%n)*n+z%n
    adj=[(idx(x+1,y,z),idx(x-1,y,z),idx(x,y+1,z+x),idx(x,y-1,z-x))
         for x in range(n) for y in range(n) for z in range(n)]
    def F(x):
        r=abs(x)
        if r<=.31:return 0.
        if r<.42:f=(r-.31)/.11*(6*.42+b/2)
        elif r<=.58:f=6*r+b/2
        elif r<.84:f=6*r+b/2+(r-.58)*b/.52
        else:f=6*r+b
        return math.copysign(f,x)
    u=[0.]*(n**3)
    u[0]=D
    v=u[:]
    low=[D];high=[]
    ext=0.
    for t in range(2,ticks+1):
        w=[v[i]+.25*(v[j]+v[k]+v[l]+v[m]-F(v[i]))-u[i]
           for i,(j,k,l,m) in enumerate(adj)]
        ext=max(ext,max(map(abs,w[1:])))
        if t%3==2:high.append(-w[0])
        else:low.append(w[0])
        u,v=v,w
    assert .42<=min(low)<=max(low)<=.58 and .84<=min(high)<=max(high)<=1.16 and ext<.31
    return dict(n=n,b=b,D=D,ticks=ticks,small=[min(low),max(low)],large=[min(high),max(high)],max_exterior=ext)
runs=[launch(n,b,D) for n in (9,13) for b,D in ((1.469,.545),(1.469,.546),(1.479,.545),(1.479,.546),(1.474,.5455))]
print(*(r for r in runs),sep='\n')
Path(__file__).with_name('results.json').write_text(json.dumps(dict(certificate=certificate,runs=runs),indent=2)+'\n')
