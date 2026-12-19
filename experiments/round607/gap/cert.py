from fractions import Fraction as Q
from math import factorial, prod
nodes=[Q(i,10000) for i in [280,270,240,197,145,93,50,20,10]]
weights=[prod(y/(y-x) for y in nodes if x!=y) for x in nodes]
def certify():
    D=6
    assert Q(245,100)**2>6 and Q(1733,1000)**2>3
    # rounding B<.001 implies delta<.034
    assert Q(64,1000)**2 > Q(4,1000)
    assert (Q(34,1000)*(1-Q(64,1000)))**2>Q(1,1000)
    for d in (4,6):
        p=d*(3*d-3)-8
        # 2d*delta < sqrt(p+8)-sqrt(p)=8/(sqrt(p+8)+sqrt(p))
        assert (2*d*Q(34,1000))**2 * 4*(p+8)<64
    # analytic continuation, tail ratio <= .01 after k=5
    h=Q(1733,2000)
    phi=sum(h**(k-1)/factorial(2*k) for k in range(1,6))+h**5/factorial(12)*Q(100,99)
    assert phi<Q(54,100)
    R=Q(11,10); r=Q(13,100)
    U=Q(54,100)*(Q(245,200)+r*(1+R)*Q(3,2)*(R+R**2/2))
    assert U<R
    assert 32*Q(245,800)*(R+R**2/2)<17
    def derivative(q):
        return sum(Q((k-1)*q**k,factorial(2*k)) for k in range(2,11))
    def remainder(q):
        return Q(10*q**11,factorial(22))*Q(100,99)
    lo=derivative(2)/(derivative(1)+remainder(1))
    hi=(derivative(2)+remainder(2))/derivative(1)
    assert Q(427,100)<lo<hi<Q(4271,1000)
    # absolute series bound for all orders k>=4. Tail ratio <=.01 from k=11
    def tail(k):
        return (k-1)*(k-2)*(2**k-lo)*Q(1733,1000)**(k-3)/factorial(2*k)
    curvature=2*(8-hi)/factorial(6)-sum(tail(k) for k in range(4,11))-tail(11)*Q(100,99)
    assert curvature>Q(7,1000)
    interp=17*prod(x/(r-x) for x in nodes)*(1+hi)
    gain=32*sum(map(abs,weights))*(1+hi)
    threshold=(Q(35,10000000)/2-interp)/gain
    assert threshold>Q(9,10**10)
    for k,x in locals().items():
        if isinstance(x,Q):print(k,float(x))
if __name__=='__main__':certify()
