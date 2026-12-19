# Verify shortest-path Taylor coefficients for R372 at X=1.
from fractions import Fraction as Q
from math import factorial
from collections import defaultdict
r=[1,4,6,9,11,14,16]
w=[73920,13860,-9240,-2464,2016,264,-231]
# Project a point perturbation onto the y response summed over x,w,z,
# killing the other spatial-direction differences and counter permutations.
# Use h=1 here. Work before wrap on an arbitrarily large periodic chain.
kernel=defaultdict(Q)
for d,v in list(zip(r,[Q(b,625000) for b in w]))+[(5,Q(16,300)),(10,Q(-1,300))]:
    kernel[d]+=v;kernel[-d]+=v;kernel[0]-=2*v
assert sum(kernel.values())==0
front={0:Q(1)}
for j in range(1,13):
    prev=front;front=defaultdict(Q)
    for d,v in prev.items():
        for k,c in kernel.items():
            front[d+k]+=v*c/((2*j)*(2*j-1))
    assert max(prev)<16*j
    expected=Q(-231,625000)**j/factorial(2*j)
    assert front[16*j]==expected
    print(j,16*j,'coefficient',float(expected))
