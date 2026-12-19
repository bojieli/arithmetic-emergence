"""Rational cross-check of nontrivial inputs and the analytic bootstrap."""
from fractions import Fraction as Q
import math
def logbounds(v):
 t=(v-1)/(v+1);assert 0<t<1
 lo=sum(2*t**(2*j+1)/(2*j+1)for j in range(30))
 return lo,lo+2*t**61/(61*(1-t*t))
l2,h2=logbounds(Q(2))
lu,hu=logbounds(Q('84.79318771573914')/64)
def eta(x):return 1+(x-4)/125
assert Q(1.00352172164823)<eta(lu+6*l2)<eta(hu+6*h2)<Q(1.00352172164825)
for x,sign in [(.30901699437494745,1),(-.8090169943749475,-1)]:
 lo,hi=sorted([sign*(4*Q(math.nextafter(x,c))+1) for c in (-math.inf,math.inf)])
 assert 0<lo and lo**2<5<hi**2
g=Q('1.004');s=Q('.12')
assert (g*s)**2 < Q('.13')**2*(1-(g*s)**2)
assert Q('1.03')**2*(1-(g*s)**2)**3>1
assert Q('.209')*g*g*12<Q('2.55')
assert Q('.000209')*g*g<Q('.00022')
assert Q('.00022')*(g*Q('1.03')*108+Q('9.36'))<Q('.027')
x=Q('2.55')*Q('1.6')**2
ch=sum(x**j/math.factorial(2*j) for j in range(20))+2*x**20/math.factorial(40)
assert x/(41*42)<Q(1,2)
neutral=Q('.027')*(ch-1)/Q('2.55')
assert neutral<Q('.06') and neutral+ch/5<Q('1.37')
print('Input and bootstrap enclosures confirmed')
