"""Independent scalar implementation and arbitrary-direction potential checks."""
from math import fsum,sqrt
from random import Random
from pathlib import Path
import json
K=.20890894205034952
C=12*(1+K)
def add(*terms):return [sum(t) for t in zip(*terms)]
def scale(a,x):return [a*v for v in x]
def mul(x,y):return [a*b for a,b in zip(x,y)]
def diff(x,y):return [a-b for a,b in zip(x,y)]
def dot(x,y):return fsum(a*b for a,b in zip(x,y))
def P(x):return [v for j in range(0,len(x),5) for v in [fsum(x[j:j+5])*.2]*5]
def Q(x):return diff(x,P(x))
def topology(m,n):
    def elem(x,y,w,z):return 5*((x%m)+m*((y%m)+m*(w%n)))+z%5
    links=[]
    for w in range(n):
        for y in range(m):
            for x in range(m):
                for z in range(5):
                    row=[]
                    for r in (1,-1,5,-5):
                        row.extend([elem(x+r,y,w,z),elem(x,y+r,w,z+r*x),elem(x,y,w+r,z)])
                    links.append(row)
    assert all(links[t][k+3 if k%6<3 else k-3]==i for i,row in enumerate(links) for k,t in enumerate(row))
    return links
links=topology(10,20)
def L(u):return [K*(6*u[i]-fsum(u[k] for k in row[:6]))+6*u[i]-fsum(u[k] for k in row[6:]) for i,row in enumerate(links)]
def T(u):return diff(u,scale(1/C,L(u)))
def terms(u,gamma,kind,force=True):
    w=Q(u);s=T(P(u))
    if kind=='saturating':
        b=[v/sqrt(1+v*v) for v in s];db=[(1+v*v)**(-1.5) for v in s]
    else:b=s;db=[1.]*len(s)
    v=T(w) if kind=='filtered' else w
    lv=L(v);bv=mul(b,v);m=mul(v,lv)
    f=-gamma*dot(b,m)
    if kind=='square':
        f+=.5*gamma*gamma*dot(bv,L(bv))
    if not force:return f
    y=add(mul(b,lv),L(bv))
    if kind=='square':
        m=diff(m,scale(gamma,mul(w,L(bv))))
        y=diff(y,scale(gamma,mul(s,L(bv))))
    if kind=='filtered':y=T(y)
    out=scale(gamma,add(T(P(mul(db,m))),Q(y)))
    return f,out,gamma*fsum(mul(db,m))
def audit():
    rng=Random(810127);result=[]
    for kind in ('original','square','saturating','filtered'):
        errs=[];sums=[];curvature=[]
        for i in range(3):
            a=[rng.uniform(-6,6) for _ in links]
            d=[rng.uniform(-1,1) for _ in links]
            g=.001 if i%2==0 else -.001
            f,x,total=terms(a,g,kind)
            eps=2**-14
            fd=(terms(add(a,scale(eps,d)),g,kind,False)-terms(add(a,scale(-eps,d)),g,kind,False))/(2*eps)
            errs.append(abs(fd+dot(d,x))/max(1,abs(fd)))
            sums.append(abs(fsum(x)-total)/max(1,abs(total)))
            if kind in ('original','square'):
                y=Q(d);s=T(P(a));w=Q(a)
                if kind=='square':
                    v=diff(w,scale(g,mul(s,w)))
                    curvature.append(abs(f+.5*dot(w,L(w))-.5*dot(v,L(v)))/dot(w,L(w)))
        result.append(dict(kind=kind,gradient=max(errs),identity=max(sums),square=max(curvature,default=None)))
    assert all(r['gradient']<1e-7 and r['identity']<1e-12 for r in result)
    return result
if __name__=='__main__':
    x=audit();print(x)
    Path('audit.json').write_text(json.dumps(x,indent=1)+'\n')
