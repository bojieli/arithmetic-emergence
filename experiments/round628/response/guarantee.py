"""All rational checks for complex-amplitude confinement, Cauchy remainder and gain budget."""
from fractions import Fraction as Q
from math import prod
T=160
R=Q(5,100000)
m=Q(359,1000)
for N,M in [(125,Q(1)),(625,Q(14,10))]:
    C=2*T*R/N
    Y=4*R
    z=(T*R/N+T*T*M/(2*N)*((1+C)*Y**2+Y**3/2))/C
    b=(R+T*M*((2*C+C*C)*Y+Q(3,2)*(1+C)*Y**2+Y**3/2))/(m*Y)
    assert max(z,b)<1
    print(N,'closure ratios mean/oscillatory',float(z),float(b),'full-range with gain <=1.25',float((Y+C)*Q(5,4)))
    for nodes in ((1,2,3),(1,2,3,4,5),(2,6,9,11,13,14),(2,6,10,13,16,18,19)):
        # scaled by 1e-6
        u=[Q(j,10**6) for j in nodes]
        n=len(nodes)
        weights=[prod(v*v/(v*v-a*a) for v in u if v!=a) for a in u]
        assert sum(weights)==1 and all(sum(w*v**(2*j) for w,v in zip(weights,u))==0 for j in range(1,n))
        # The generating function for the first non-cancelled tail has numerator product r_j²
        # and denominator product (1-r_j² z). At z=1 all later terms have one sign.
        tail=(Y+C)/R*prod((v/R)**2/(1-(v/R)**2) for v in u)
        amp=sum(abs(w)/v for w,v in zip(weights,u))
        print(nodes,'tail',float(tail),'readout multiplier',float(amp),'coeffs',*(str(w) for w in weights))
        for bits in (24,26,28,32):
            # No clipping at stated full scale guaranteed by complex ball
            eps=tail+amp*Q(1,2000)*Q(4,3)/(2**bits)
            if nodes==(2,6,10,13,16,18,19) and bits==26:assert eps<Q(8,10**6)
            print('bits',bits,'eps',float(eps))
# Schwarz's lemma gives no clipping even on the narrower full scale.
for N in (125,625):
    X=Q(4)+Q(2*T,N)
    assert X*Q(3,10**6)*Q(5,4)<Q(25,10**6)
    # coefficients (3/2,-3/5,1/10), nodes 1,2,3 micro
    z=[Q(j,50)**2 for j in (1,2,3)]
    truncation=X*prod(q/(1-q) for q in z)
    for bits in (22,23,24,28):
        eps=truncation+Q(11,6)*25*Q(4,3)/(2**bits)
        if bits==24:assert eps<Q(37,10**7)
        if bits==28:assert eps<Q(25,10**8)
        print('tight range N bits eps',N,bits,float(eps))
