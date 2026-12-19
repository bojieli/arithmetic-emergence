import stencil,curl
from experiment import *
from math import pi
def pair(n_v,v,t,n):
 a=mul(plus(mul(n_v,cos(t)),v,sin(t)),.6)
 p=shell(n,0,a,1);k=shell(n,0,mul(n_v,.4),1);q=plus(p,k)
 h=tt(skew(n,k),0);denom=den(n,0,q)
 old=F(n,0,p,q,2)
 new=curl.improvement(n,0,p,q)
 v=contract(h,old).real;extra=contract(h,new).real
 # The ij improvement is independent of temporal frequencies.
 assert length(div(skew(n,k),new))<1e-10
 return v,v+extra,denom
print('normal power n raw_arm1_F raw_arm2_F raw_difference_F corrected_arm1_F corrected_arm2_F corrected_difference_F arm1_D arm2_D raw_difference_V corrected_difference_V')
for base in [(1,2,3),(2,-3,1),(1,1,1),(1,1,0)]:
 e=mul(base,1/length(base));u=cross(e,(1,0,0));u=mul(u,1/length(u));v=cross(e,u)
 for j in (0,1,1.5,2):
  for n in (4,8,16,32,64,128):
   t=.2/n**j
   a,b,d=pair(e,u,t,n)
   f,g,w=pair(e,v,t,n)
   V=(.6*sin(t))**2/sqrt(2);D=-.96*sin(t/2)**2
   print('_'.join(map(str,base)),j,n,*['%.10g'%x for x in [a/V,-f/V,(a-f)/(2*V),b/V,-g/V,(b-g)/(2*V),D/d,D/w,.5*(a/d-f/w)*D/V,.5*(b/d-g/w)*D/V]])
