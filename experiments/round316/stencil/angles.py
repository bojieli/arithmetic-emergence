import stencil
from experiment import *
from precision import gap as precise
def test(n,t):
 a=(.6*sin(t),0.,.6*cos(t));b=(0.,0.,.4)
 vs=(a,geometries[0][1],b,geometries[0][3])
 p=shell(n,0,a,1);k=shell(n,0,b,1);q=shell(n,0,vs[1],1)
 h=tt(skew(n,k),0)
 u=plus(p,k);z=den(n,0,u);w=contract(h,F(n,0,p,u,2))
 gap,err,rows=run(n,0,vs,(1,1,1),0)
 A,B,g=leg(n,0,p,q,k,h,2)
 return z,w,w/z,rows[-1][4],add(A,B),freq(n,0,u[1:]),-u[0]
def solution(n,w,z,V,T):
 r=sin(.8*z/n)/sin(.8*w/n)if n else z/w
 return V*(1+exp(1j*z*T)*(-cos(w*T)+1j*r*sin(w*T)))
tag=stencil.variant
print('power n D preciseD numerator_ratio V_ratio abs_V_error ward recoil_error D_error duration_error')
for power in [0,.5,1,1.5,2]:
 for n in (4,8,16,32,64,128):
  t=.2/n**power
  z,w,v,r,R,a,b=test(n,t)
  Z,W,V,s,S,A,B=test(0,t)
  p=precise(n,tag,power);T=25.6*n*n
  length_err=abs(solution(n,a,b,v,T)/solution(0,A,B,V,T)-1)if power==1 else -1
  print(power,n,*['%.11g'%x for x in [z,p,(w/W).real,(v/V).real,abs(v/V-1),r,normdiff(R,S)/size(S),abs(z/p-1),length_err]])
with open(tag+'_axis.txt','w')as out:
 print('n d1_n2 d1_n4 d2_n2 d2_n4 d3_n2 d3_n4',file=out)
 for n in (4,8,16,32,64,128,512,2048):
  print(n,*['%.10g'%(precise(n,tag,dim=j)*n**h)for j in (1,2,3) for h in (2,4)],file=out)
