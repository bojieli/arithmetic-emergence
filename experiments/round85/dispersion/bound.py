"""Exact rational interval and integer dual certificates."""
from fractions import Fraction as F
from search import values,points
def log_bounds(r):
    # Enclose -log r from the positive atanh series.
    z=(1-r)/(1+r)
    lo=2*sum(z**(2*i+1)/(2*i+1) for i in range(24))
    return lo,lo+2*z**49/(49*(1-z*z))

def intervals(l,r):
    ulo=5*(2+l-1/l)/log_bounds(l)[1]
    uhi=5*(2+r-1/r)/log_bounds(r)[0]
    xl=l+F(76,5)*ulo
    xh=r+F(76,5)*uhi
    yl=1/r-2+F(76,5)*ulo
    yh=1/l-2+F(76,5)*uhi
    assert 0<ulo<uhi and min(xl,yl)>0
    return (ulo,uhi),(xl*yl-1,xh*yh-1),(2+xl+yl,2+xh+yh)

def certificate():
    l=F('0.4152118408701197');r=F('0.4152118408701200')
    assert intervals(l,l)[1][1]<0<intervals(r,r)[1][0]
    (u,v),_,(s,t)=intervals(l,r)
    assert s>4
    d=s*(s-2)/8
    D=t*(t-2)/8
    e=4*d*d/3-(2*(t-2)+t*t)/16
    E=4*D*D/3-(2*(s-2)+s*s)/16
    C=F(101,100)
    lo=u*e*C*C/D;hi=v*E*C*C/d
    assert F('0.00329017')<lo<hi<F('0.00329018')<C/300<C*C/45
    support=[(3,3,1),(4,1,0),(4,2,1)]
    p=[F(293,1245),F(41,498),F(1699,2490)]
    moment=[sum(t*x for t,x in zip(p,col)) for col in zip(*(values(z) for z in support))]
    assert moment==[1,F(101,5),0]
    # R=sum n_i^2 and H=5 sum n_i^4-3R^2.
    # For R>=23 use H<=2R^2. Lower bound is increasing and positive.
    assert 245*23**2-9650*23+92925>0 and 490*23-9650>0
    equal=[]
    for point in points(4):
        _,R,H=values(point)
        if R>=23:continue
        gap=249*R**2+92925-9650*R-2*H
        assert gap>=0
        if not gap:equal.append(point)
    assert equal==support
    result=sum(v*values(z)[1]**2 for v,z in zip(p,support))
    assert result==(-92925+9650*F(101,5))/249==F(102005,249)
    B=result*F(15,2)/625/120
    print('r',float(l),float(r),'h²',float(u),float(v))
    print('critical B',float(lo),float(hi),'optimal B',float(B),'relative speed coefficient',float((B-hi)/(2*C)))
    return dict(critical=[float(lo),float(hi)],optimal=str(B),support=support,weights=list(map(str,p)))
if __name__=='__main__':certificate()
