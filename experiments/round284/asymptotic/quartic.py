"""Enclose the fourth-order interaction in a bracket of exact resonances."""
import cubic as c,theory as t
from interval import I,D
from pathlib import Path
import json
class Z:
    def __init__(self,x,y=0):
        if isinstance(x,Z):self.a,self.b=x.a,x.b
        else:self.a,self.b=I(x),I(y)
    def __add__(self,o):
        o=Z(o);return Z(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Z(-self.a,-self.b)
    def __sub__(self,o):return self+-Z(o)
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        o=Z(o);return Z(self.a*o.a-self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=Z(o);w=Z(o.a,-o.b)
        return self*w*(1/(o.a**2+o.b**2))
def wave(x,n,ideal):
    u=c.mode(x[0],n,x[1],ideal)
    return Z(u[0][0],-u[0][1]),[Z(*v) for v in u[1]]
def op(x,n):
    v,high=x
    K=c.K0/n**2;H=1+c.K0-K
    sign=-1 if high else 1
    m=6*(1-sign*c.cos(v));w=6*(1-sign*c.cos(5*v))
    l=K*m+H*w
    b=K*(I('.8')*m+I('.2')*6*(1-c.cos(4*v)))
    return l,b,1-l/c.C
def plus(x,y):return x[0]+y[0],x[1]!=y[1]
def calc(n,k,ideal,blend=None):
    q=I('.2')/(n*I(3).sqrt())
    p=[(q,False),(q,False),(-k,True),(k-2*q,True)] if n<63 else [(q,False),(-q,False),(-k,True),(k,True)]
    modes=[wave(x,n,ideal) for x in p]
    a,b,d,e=[u[0] for u in modes]
    phase=a*b*d
    assert phase.b.l>0
    R=e.a-phase.a
    if blend is None:return R
    def K(x,y):
        A,B,C=[op(z,n) for z in [x,y,plus(x,y)]]
        return I('.32')*A[2]*B[2]*C[2]*(A[blend]+B[blend]+C[blend])
    def pair(i,j):
        x=plus(p[i],p[j]);l=op(x,n)[0]
        w=K(p[i],p[j])
        F=[a*b*w for a,b in zip(modes[i][1],modes[j][1])]
        a,b,c0,d=I(1),I(0),I(0),I(1)
        r=modes[i][0]*modes[j][0]
        steps=[2+I('.04')*(f-l) for f in c.drive(ideal)]
        for u in steps:a,b,c0,d=u*a-c0,u*b-d,a,b
        def seq(v,z):
            out=[]
            for t,u in zip(steps,F):
                out.append(v)
                v,z=v*t-z+u*I('.04'),v
            return v,z,out
        X,Y,_=seq(Z(0),Z(0))
        gap=2*r.a-a-d
        assert abs(gap).l>0
        det=r*gap
        v=((r-d)*X+Y*b)/det
        z=((r-a)*Y+X*c0)/det
        return seq(v,z)[2],gap
    pairs={(i,j):pair(i,j) for i in range(4) for j in range(i+1,4)}
    values=[]
    for i in range(4):
        total=Z(0)
        for j in range(4):
            if i==j:continue
            l,h=[v for v in range(4) if v!=i and v!=j]
            w=K(p[j],plus(p[l],p[h]))
            total+=sum(a*b*y*w for a,b,y in zip(modes[i][1],modes[j][1],pairs[l,h][0]))
        values.append(total.b/8)
    assert all(x.l>0 for x in values)
    return [c.enc(x) for x in values],min(abs(g).l for y,g in pairs.values())
def test(n,ideal):
    if n==63:
        q=.2/n/(3**.5);a,b=0.,.05
        for _ in range(55):
            u=.5*(a+b)
            if t.m.eig(q,n,1)[0]+t.m.eig(t.m.pi-u,n,1)[0]>t.m.pi:a=u
            else:b=u
        x=D(str(u))
    else:x=D(str(t.beta(n)))
    width=D('1e-12')
    k=I(x-width,x+width)
    a=calc(n,I(k.l),ideal);b=calc(n,I(k.h),ideal)
    assert (a*b).h<0
    values,gap=calc(n,k,ideal,0)
    blend,_=calc(n,k,ideal,1)
    return dict(n=n,ideal=ideal,beta=c.enc(k),left=c.enc(a),right=c.enc(b),weights=values,blend=blend,min_gap=str(gap))
def upper(ideal):
    corner,s=c.half(c.C,ideal)
    low,_=c.half((1+c.K0)/64**2,ideal)
    margin=low+corner
    assert s.l>0 and margin.l>0 and corner.l>-1
    return c.enc(margin)
if __name__=='__main__':
    hits=[test(n,i) for n in range(32,64) for i in (True,False)]
    out=dict(bounds=[upper(i) for i in (True,False)],hits=hits)
    print(len(hits),out['bounds'])
    Path('certified.json').write_text(json.dumps(out,indent=2)+'\n')
