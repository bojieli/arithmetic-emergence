"""Critical axial precision diagnostic and held-out oblique configurations."""
import stencil
from experiment import *
from precision import gap
base=(1,2,3)
e=mul(base,1/length(base));trans=cross(e,(1,0,0));trans=mul(trans,1/length(trans))
def test(n,v,s0,t):
 a=mul(plus(mul(v,cos(t)),s0,sin(t)),.6)
 p=shell(n,0,a,1);k=shell(n,0,mul(v,.4),1);q=plus(p,k)
 return contract(tt(skew(n,k),0),F(n,0,p,q,2)).real,den(n,0,q)
print('type n exponent numerator_ratio denominator_ratio response_ratio double_gap_over_decimal')
for n in (4,8,16,32,64,128):
 for j in (0,1,2,3):
  t=.2/n**j
  d,G=test(n,(0,0,1),(1,0,0),t)
  Z=gap(n,stencil.variant,j)
  V=-(.6*sin(t))**2/sqrt(2);D=-.96*sin(t/2)**2
  print('axis',n,j,*['%.10g'%x for x in (d/V,D/Z,d/V*D/Z,G/Z)])
  if j==3:continue
  u,x=test(n,e,trans,t)
  print('oblique',n,j,*['%.10g'%z for z in (-u/V,D/x,-u/V*D/x)],'na')
