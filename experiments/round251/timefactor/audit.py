"""Direct forward/backward strobes compared with four-tick canonical energy."""
import decimal as dec
from decimal import Decimal as D
import math,json,random
dec.getcontext().prec=85
r=1+(D('84.79318771573914').ln()-4)/125
L=12*(1+D('.20890894205034952'))
e=(D(1),r,r,D(1))
def factors(lam,j):
    u,v=1+r-lam/25,1+1/r-lam/25
    l=[u,v,v,u]
    a,b,c,d=D(1),D(0),D(0),D(1)
    for i in range(j,j+4):
        w=l[i%4]
        a,b,c,d=w*a-c,w*b-d,a,b
    assert abs(a*d-b*c-1)<D('1e-81')
    assert abs(-b-u*v*(v if j in (0,3)else u)+u+v)<D('1e-81')
    Y=(2-a-d)/4
    y=lam/100*(r+1/r-lam/25)*(u+v+u*v)
    assert abs(Y-y)<D('1e-81')
    # The common positive multiplier is computed in binary64.
    f=D(1) if lam==0 else D(math.atan2(float(y.sqrt()),float((1-y).sqrt())))/D(float((y*(1-y)).sqrt()))
    return (a,b,c,d),l,f
def direct(x,p,l,j):
    prev,cur=p,x
    for t in range(j,j+4):
        cur,prev=l[t%4]*cur-prev,cur
    pos=cur
    cur,prev=x,p
    for t in range(j-1,j-4,-1):
        cur,prev=prev,l[t%4]*prev-cur
    return x*x-prev*pos
rng=random.Random(251205)
grid=[D(0),D('1e-40'),D('1e-17'),L]+[D(rng.random())*L for _ in range(128)]
out=[]
for j in range(4):
    top=D(0);drift=D(0);count=0;zeros=0
    for lam in grid:
        (a,b,c,d),l,f=factors(lam,j)
        assert f>0 and b<0
        for x,p in [(D(0),D(1)),(D(1),D(0)),(e[j],e[j-1]),(D(rng.uniform(-1,1)),D(rng.uniform(-1,1)))]:
            for n in [1,2,8,32]:
                h=D('.2')/n
                N2=-4*f/b
                E1=N2*direct(x,p,l,j)/(2*(4*h)**2)
                E2=f*(c*x*x+(d-a)*x*p-b*p*p)/(8*h*h)
                zero=lam==0 and x==e[j] and p==e[j-1]
                if zero:
                    zeros+=1;assert max(abs(E1),abs(E2))<D('1e-76')
                    continue
                count+=1;assert min(E1,E2)>0
                top=max(top,abs(E1/E2-1))
                if lam==0:
                    drift=max(drift,abs(E2/(-b*(p-e[j-1]/e[j]*x)**2/(8*h*h))-1))
    assert top<D('1e-39') and drift<D('1e-75')
    lo,hi=[factors(x,j)for x in [D(0),L]]
    def N2(t):return float(-4*t[2]/t[0][1])
    out.append(dict(phase=j,count=count,neutral_null=zeros,relative=float(top),drift=float(drift),minus_B_min=float(-hi[0][1]),N2=[N2(lo),N2(hi)]))
print(json.dumps(out,indent=2))
