"""Coarse rational inequalities for all charged modes in a weak, four-tick reference."""
from fractions import Fraction as F
from math import comb
def certificate():
 # Series bound for ln x when x > 1.
 def log_bracket(x):
  z=(x-1)/(x+1)
  a=sum(2*z**(2*j+1)/(2*j+1) for j in range(400))
  return a,a+2*z**801/(801*(1-z*z))
 lower=F('34.8')
 upper=F('85.2')
 b=F('.21')
 l,c0,c1=F('.208'),F('14.50'),F('14.51')
 g=F('.001')
 diagonal=max(4-log_bracket(lower)[0],log_bracket(upper)[1]-4)/125+2*g*b*c1/25
 off=b/(125*lower)
 assert diagonal<F('.004') and off<F('.00005')
 # Charged interval. The upper envelopes are convex as functions of lambda.
 x=lambda t: 2+F('.004')-t/25
 lo=2-F('.004')-(c1-l)/25
 hi=x(l)
 t=lambda v:(v*v-2)**2-2
 assert lo*lo>2
 tl=t(lo);th=t(hi)
 sep=-(th+t(x(c0-l)))
 assert sep>0
 # Bound the trace perturbation with unsigned transfer matrices.
 B=F('2.01')
 e=F('.00005')
 def growth(terms):
  return 2*sum(a*sum(comb(i,j)*e**j*B**(i-j) for j in range(2,i+1,2)) for i,a in terms.items())
 e4=growth({4:1,2:4,0:2})
 e8=growth({8:1,6:8,4:20,2:16,0:2})
 err=2*e4+(8*e4+e4**2+e8)/2
 gap=(2+tl)*(2-th)
 assert err<min(gap,sep**2/4)
 return {k:float(v) for k,v in dict(diagonal=diagonal,off=off,lo=lo,hi=hi,tmin=tl,tmax=th,sep=sep,e4=e4,e8=e8,err=err,end_gap=gap,mid_gap=sep**2/4).items()}
if __name__=='__main__':print(certificate())
