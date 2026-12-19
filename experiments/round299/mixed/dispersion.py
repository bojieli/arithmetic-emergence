"""Recalibrate the stress after hard stationary exchange shifts the scalar dispersion."""
from model import *
from math import acos
def witness(s,leg,k=None):
 # Third branch acts as a stationary source for both endpoints i and j.
 i,j=s.ab[leg]
 if k is None:k=3-i-j
 def selfenergy(x):
  if x==k:return 0.
  z=s.ab.index(tuple(sorted((x,k))))
  p=s.info[z][0][4]
  return inner(p,rev(p)).real/(s.L[z]*s.w)
 a=selfenergy(i);b=selfenergy(j)
 d=s.d[leg];u=max(range(3),key=lambda i:abs(d[i]))
 t=exp(-1j*s.t);F=s.F[leg]
 P=unpack(s.info[leg][0][4])
 Q=unpack(force(F,(1,conj(t)),(1,t)))
 h=2*sin(s.t)
 A=(P[0][0]-Q[0][0])/sin(s.t)**2
 # Effective matter inverse changes by -sigma_i. Delta[theta_i]=-sigma_i/(2sin theta_i).
 dx=-a/h;dy=-b/h;dk=dy-dx
 # Interpolated derivative of old vertex when fed the new temporal phases.
 old=plus(force(F,(0,-1j*dx*t),(1,t)),force(F,(1,t),(0,-1j*dy*t)))
 # Use divided difference along one varying coordinate, holding spectator current fixed.
 J=[h]+[4*P[0][i]/(A*h)for i in range(1,4)]
 dJ=[cos(s.t)*(dx+dy),0.,0.,0.]
 dJ[u+1]=-(a-b)/d[u]
 def item(i,j):
  current=A*(J[i]*dJ[j]+J[j]*dJ[i])/4
  if i==0 and j:
   current+=dk*(t*Q[0][j]/h+.5j*P[0][j])
  return current
 new=tuple(item(i,j)*(1 if i==j else sqrt(2))for i,j in idx)
 # Independent numerical comparison of the old and shifted vertices.
 def direct(parameter):
  v=acos(cos(s.t)+.5*parameter*a);w=acos(cos(s.t)+.5*parameter*b)
  h1=2*sin(.5*(v+w))
  dd=2*sin(.5*(w-v));j1=[h1]+J[1:]
  j1[u+1]+=(2*(cos(w)-cos(v)))/d[u]
  assert abs(dot(d,j1[1:])+dd*h1)<1e-9
  def value(i,j):
   z=A*(j1[i]*j1[j]-J[i]*J[j])/4+P[i][j]
   if i==0 and j:
    z=(z+dd*t*Q[i][j]/h)*exp(.5j*(w-v))
   # Spatial improvement contains an additional O(dd²) term. It has zero derivative at zero.
   return z
  corrected=tuple(value(i,j)*(1 if i==j else sqrt(2))for i,j in idx)
  interp=force(F,(1,exp(-1j*v)),(1,exp(-1j*w)))
  return plus(corrected,interp,-1)
 coeff=plus(new,old,-1)
 if max(a,b,abs(a),abs(b))<2 and abs(d[u])>.5:
  h0=2e-5
  numerical=vector(plus(direct(h0),direct(-h0),-1),.5/h0)
  assert norm(plus(numerical,coeff,-1))<1e-8
 return coeff,abs(a-b),abs(dJ[u+1])
def evaluate(s):
 x,V,_=s.prepare('+')
 W=cache(lambda n:metric(V(n)))
 b=cache(lambda n:s.bstar(x,W,n))
 allJ=s.M(x,b,0)
 result=[]
 for ell,(i,j)in enumerate(s.ab):
  k=3-i-j
  A,delta,ratio=witness(s,ell)
  C=vector(A,base[i]*conj(base[j])*abs(base[k])**2)
  single=mask(W,ell)
  b0=cache(lambda n:s.bstar(x,single,n))
  own=s.M(x,b0,0)[ell]
  J=plus(allJ[ell],own,-1)
  defect=plus(J,divergence(C,C,C,s.d[ell]))
  # Static minimal right inverse has no 00 element or stress on the two-dimensional transverse block.
  result.append((norm(J),norm(C),norm(defect),delta,ratio,abs(C[0])))
 return result
if __name__=='__main__':
 with open('dispersion.txt','w')as out:
  print('r epsilon u leg mixed_norm correction_norm residual abs_sigma_diff abs_current_diff abs_00',file=out)
  pm=0;sm=0
  for r in (0,1,2):
   for e in (1.,.25):
    for u in [.19]+[.16/(2**j)for j in range(11)]:
     for i,z in enumerate(evaluate(System(r,e,u,True))):
      if u==.19:pm=max(pm,z[2])
      if i==0:sm=max(sm,z[2])
      if i==0 or u==.19:print(r,e,u,i,*['%.10g'%v for v in z],file=out)
 assert max(pm,sm)<1e-8
 print('max_primary_error %.9g max_soft_error %.9g'%(pm,sm))
