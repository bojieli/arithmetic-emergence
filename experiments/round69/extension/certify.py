"""Finite contraction certificate using rational arithmetic after proposing a numerical inverse."""
from math import log,factorial
from fractions import Fraction as Q

def certify(g):
    n=len(g)
    m=n//2+1
    S=10**15
    u=[round(log(v)*S) for v in g[:m]]
    # For |x|<=3, exp(|x|)<27, Taylor remainder < 0.5/S
    assert 54*3**40*S<factorial(40)
    def ex(d):
        assert abs(d)<=3*S
        x=Q(d,S)
        s=1
        for j in range(39,0,-1):s=1+x*s/j
        return round(s*S)
    J=[];R=[]
    for i in range(m):
        a=[0]*m;a[i]=4*S
        r=4*u[i]
        for step,w in [(1,5),(-1,5),(5,20),(-5,20)]:
            j=(i+step)%n;j=min(j,n-j)
            e=ex(u[j]-u[i])
            r+=w*(e-S)
            a[j]+=w*e
            a[i]-=w*e
        J.append(a);R.append(r)
    # The float arithmetic is only used to propose integer entries for B.
    aug=[[a/(20*S) for a in row]+[float(i==j) for j in range(m)] for i,row in enumerate(J)]
    for i in range(m):
        p=max(range(i,m),key=lambda j:abs(aug[j][i]))
        aug[i],aug[p]=aug[p],aug[i]
        aug[i]=[a/aug[i][i] for a in aug[i]]
        for j in range(m):
            if i!=j and aug[j][i]:
                aug[j]=[a-aug[j][i]*b for a,b in zip(aug[j],aug[i])]
    B=[[round(x*S) for x in row[m:]] for row in aug]
    norm=Q(max(sum(map(abs,b)) for b in B),S)
    resid=Q(max(map(abs,R))+50,20*S)
    defect=Q(max(sum(abs(20*S*S*(i==j)-sum(x*y for x,y in zip(b,col))) for j,col in enumerate(zip(*J))) for i,b in enumerate(B)),20*S*S)
    radius=Q(1,10**10)
    # Jacobian change at sup distance r is bounded by 2 * 2.5 * 27 * 2r < 300r.
    assert 2*radius<=1 and max(abs(u[i]-u[min((i+s)%n,n-(i+s)%n)]) for i in range(m) for s in [1,-1,5,-5])<2*S
    lip=defect+norm*(Q(5,S)+300*radius)
    assert lip<1 and norm*resid+lip*radius<radius
    return dict(radius=float(radius),B_norm=float(norm),F_bound=float(resid),Lipschitz_bound=float(lip),q_numerators=u,scale=S)
