from experiment import *
def real(a):return tuple(v.real for v in a)
def fit(n):
 p,q,k,_=geometries[0]
 p=shell(n,0,p,1);q=shell(n,0,q,-1);K=shell(n,0,k,1)
 S,hS,_,_=emitter(n,0,p,q)
 R=plus(S,K);d=skew(n,R);hK=tt(skew(n,K),0)
 M=avg(n,R,matter(n,0,p,q,K,hK))
 E=avg(n,R,gravity(near(n,S),avg(n,S,hS),near(n,K),hK if not n else avg(n,K,hK),near(n,R)))
 A=real(div(d,M));B=real(div(d,E))
 a=dot(A,A);b=dot(B,B);c1=dot(A,B);gram=a*b-c1*c1
 assert gram>0
 for cent in (0,2):
  x,y,_=leg(n,0,p,q,K,hK,cent)
  W=add(x,y);v=div(d,W)
  wa=dot(A,real(v));wb=dot(B,real(v))
  alpha=(c1*wb-b*wa)/gram;beta=(c1*wa-a*wb)/gram
  norm=length(d)*(size(W)+size(M)+size(E))
  least=length(plus(plus(v,A,alpha),B,beta))/norm
  imag=length(tuple(t.imag for t in v))/norm
  print(n,cent,*['%.10g'%t for t in (alpha,beta,least,imag,gram)])
  if n:assert least>1.e-10
  else:assert least<1e-12 and abs(alpha-1)<1e-12 and abs(beta-1)<1e-12
print('n center fitted_matter fitted_tensor min_normalized_divergence imaginary_floor gram_determinant')
for n in resolutions:fit(n)
