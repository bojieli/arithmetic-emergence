from model import *
rnd=random.Random(299)
def randvec(n):return tuple(complex(rnd.uniform(-1,1),rnd.uniform(-1,1))for j in range(n))
def verify(s,x,V):
 # Compact variations; sample interior of arbitrary histories for the adjoint and action identities.
 W=cache(lambda n:metric(V(n)))
 u=cache(lambda n:randvec(3))
 q=cache(lambda n:tuple(randvec(4)for _ in s.ab) if abs(n)<=2 else ((0j,)*4,)*2)
 Z=cache(lambda n:tuple(randvec(10)for _ in s.ab) if abs(n)<=2 else (zero,zero))
 R=cache(lambda n:rightop(s,q,n))
 B=cache(lambda n:s.B(x,u,n))
 a=max(vmax(combine(s.D(R,n),q(n),-1))for n in range(-5,6))
 b=max(vmax(combine(s.D(B,n),s.M(x,lambda j:s.kinetic(u,j),n),-1))for n in range(-5,6))
 c=abs(sum(inner(u(n),s.mstar(x,q,n)).real-actionprod(q(n),s.M(x,u,n))for n in range(-5,6)))
 d=abs(sum(actionprod(rightstar(s,Z,n),q(n))-actionprod(Z(n),R(n))for n in range(-5,6)))
 def action(h):
  var=cache(lambda n:combine(W(n),Z(n),h))
  _,f,y=peak(s,x,var)
  return sum(inner(y(n),plus(s.kinetic(y,n),f(n),-2)).real for n in range(-7,8))
 C,f,y=peak(s,x,W)
 diff=abs((action(1)-action(-1))/2-2*sum(actionprod(Z(n),C(n))for n in range(-2,3)))
 # Compare to eliminating the induced scalar gauge displacement at leading order.
 U={-1:randvec(3),0:randvec(3)}
 for j in range(10):U[j+1]=plus(plus(vector(U[j],s.z),U[j-1],-1),f(j),1/s.w)
 induced=cache(lambda n:s.B(x,lambda m:plus(U[m],y(m),-1),n))
 repair=cache(lambda n:combine(s.B(x,lambda j:U[j],n),C(n)))
 projection=max(vmax(combine(repair(n),combine(induced(n),rightop(s,lambda j:s.D(induced,j),n),-1),-1))for n in range(2,9))
 return a,b,c,d,diff,projection
def run():
 worst=[0]*6
 for r in (0,1,2):
  for e in (1.,.25):
   s=System(r,e)
   for case in ('+','-','mix'):
    for rad in (False,True):
     x,V,gap=s.prepare(case,rad)
     worst=list(map(max,worst,verify(s,x,V)))
 print('D_right D_B_minus_M_L M_adjoint A_adjoint delta_action projection_equivalence')
 print(*['%.9g'%t for t in worst])
 assert max(worst)<1e-8
if __name__=='__main__':run()
