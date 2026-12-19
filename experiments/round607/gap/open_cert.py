from cert import Q,factorial,prod,certify
nodes=[Q(x,100000) for x in [1200,1165,1065,913,725,525,338,185,85,50]]
weights=[prod(y/(y-x) for y in nodes if x!=y) for x in nodes]
def g(d,k,z,lmax=10):
    return sum((-3*d*z)**i*Q((z//2)**k,factorial(2*(k+i)+2)) for i in range(lmax+1))
def certify_open(d):
    r=Q(6,100); R=Q(11,10); m=Q(245,800); P=R+R**2/2
    U=Q(54,100)*(4*m+(1+R)*(m*(4+r/2)*(2*r+r*r)+r*Q(3,2)*P))
    V=((1+r)*m*P+d*(r+(4+r/2)*(3*r+r*r)))/2
    assert U<R and V<1
    def slope(z,lmax):
        return sum((k-1)*g(d,k,z,lmax) for k in range(2,11))
    def tail(z):
        return Q(10*(z//2)**11,factorial(24))*Q(100,99)
    lo=slope(4,9)/(slope(2,10)+tail(2))
    hi=(slope(4,10)+tail(4))/slope(2,9)
    assert Q(37,10)<lo<hi<Q(41,10)
    def excess(k):
        # k >= 4, g(k,4)/g(k,2) >= 2^k * (1-9/132)
        return (k-1)*(k-2)*Q(1733,1000)**(k-3)*Q(2**k,factorial(2*k+2))
    curvature=2*(g(d,3,4,9)-hi*g(d,3,2,10))-sum(excess(k) for k in range(4,11))-excess(11)*Q(100,99)
    assert curvature>Q(12,100000)
    interp=32*prod(x/(r-x) for x in nodes)*(1+hi)
    gain=32*sum(map(abs,weights))*(1+hi)
    threshold=(Q(30,10**9)-interp)/gain
    assert threshold>Q(8,10**12)
    assert Q(3,10**13)**2 < (Q(8,10**12))**2*4*min(nodes)
    for k,x in locals().items():
        if isinstance(x,Q):print(k,float(x))
    return float(lo)
if __name__=='__main__':
    certify()
    for d in [Q(1,2),Q(3,4)]:certify_open(d)
