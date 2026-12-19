"""Exact rational safeguards for the radial no-dispersion argument."""
from fractions import Fraction as F
from math import comb,factorial
import json
def C(m,b):
 return sum(F(comb(5,j)*factorial(j),2**j*m**(j+1))*b**(5-j) for j in range(6))
# Energy from the two half-action pulses.
cap=4*F(22,7)**2/3+F(31,10)**2/4
assert cap<16
W=2**18; R=20000*W;a=W//4
assert 16<F(6,10)*(F(6,10)-F(1,2))*W**2
assert C(2,1)/(6*a*a)<1
front=F(7,160)-F(15,4)*W*C(3,1)/a**3
assert front>F(437,10000)
rad=front**2/(15*W)
floor=(rad-F(16,W*W)-F(1,2*R))/(F(1,16)-F(1,2*R))
assert floor>F(4,100000)**2
# For the conditional finite-time criterion at N<=1.
assert C(2,2)/(6*300**2)<F(1,10000)
assert C(3,2)/300**3<F(1,10**6)
# exp(.39) > 2000/1360 by positivity of the Taylor series.
assert sum(F(39,100)**j/factorial(j)for j in range(5))>F(2000,1360)
assert F(39,100)+F(640,3*1360**3)<F(391,1000)
assert F(39,200)+C(2,1)/(6*1360**2)<F(1,5)
print(json.dumps(dict(W=W,Radius=R,initial_coefficient=float(cap),front_lower=float(front),radiative_lower=float(rad),initial_upper=float(F(16,W**2)),mass_floor=float(floor)**.5,numerical_test_loss_upper=float(C(3,2)/300**3)),indent=2))
assert F(18705,10000)+C(2,2)/(6*300**2)<2
assert (F(3,1000)-F(161,100000)-F(1,1000))/(F(1,16)-F(1,1000)) > F(79,1000)**2
