from math import *
import random
def angular(a):
 if abs(a)<1e-10:return 1-a/3+a*a/5
 return atan(sqrt(a))/sqrt(a) if a>0 else atanh(sqrt(-a))/sqrt(-a)
def sig(v,c):return v*v*(1-1/(c*c))/(1-v*v)
def integral(a):
 # Simpson on [0,1]
 n=8192
 return fsum((4 if j%2 else 1 if j in (0,n) else 2)/(1+a*(j/n)**2) for j in range(n+1))/(3*n)
with open('speeds.txt','w')as out:
 print('v speed Gamma angular quadrature_diff response_cap optimized_cap tensor_binding_floor optimized_tensor_floor trial_aspect',file=out)
 for v in [.5,.68,.9,.99,.999]:
  u=1-v*v;goal=1+v*v
  for c in [(1+v)/2,1.,1.1,2.,10.,inf]:
   a=sig(v,c)
   F=angular(a);ref=integral(a)
   def trial(x):
    t=exp(x)
    return (angular((1+a)/t**2-1)/t)**2/((2+1/t**2)/3)
   lo,hi=-3,3
   for _ in range(60):
    x=(2*lo+hi)/3;y=(lo+2*hi)/3
    if trial(x)<trial(y):lo=x
    else:hi=y
   opt=max(trial((lo+hi)/2),F*F)
   print(v,c,1/sqrt(u),F,abs(F-ref),u/sqrt(F),u/opt**.25,(goal/u)**4*F*F,(goal/u)**4*opt,exp((lo+hi)/2),file=out)
   assert abs(F-ref)<1e-9 and F>=angular(sig(v,inf))-1e-13
with open('kinetic.txt','w')as out:
 print('a b d v source energy_derivative_error frequency_derivative_error',file=out)
 for a,b,d in [(0,0,1),(1,0,0),(1,-1,0),(.2,.4,.8),(.7,-.7,.3)]:
  for v in [0,.5,.68,.9,.99,.999,1]:
   p=v;m=sqrt(1-v*v)
   def A(t):return 1+2*a*t
   def B(t):return p*p*(1-2*b*t)+m*m*(1-2*d*t)
   def body(t):return .5*(1/A(t)+B(t))
   def omega(t):return sqrt(B(t)/A(t))
   def slope(F,h=1e-5):return (F(-h)-F(h))/(2*h)
   f=a+b*v*v+d*(1-v*v)
   print(a,b,d,v,f,abs(slope(body)-f),abs(slope(omega)-f),file=out)
   assert max(abs(slope(body)-f),abs(slope(omega)-f))<1e-8
with open('derivatives.txt','w')as out:
 print('v q omega increment_time_derivative multiplier_ratio',file=out)
 for v in [.68,.9,.999,1.]:
  bigger=0
  for i in range(1,17):
   q=2.**(-i);p=v;m2=1-v*v
   E=sqrt((p+.5*q)**2+m2);e=sqrt((p-.5*q)**2+m2)
   w=E-e;delta=w*w/(2*E*e)
   print(v,q,w,delta,bigger/delta,file=out);bigger=delta
rng=random.Random(144)
with open('mixed.txt','w')as out:
 print('cases min_inverse_ratio max_negative_pencil_violation min_subsonic_eigenvalue',file=out)
 n=0;minR=1;viol=0;least=1
 # Two-field positive kinetic and unit spatial stiffness, odd mixed space-time term 2 omega k_z D.
 for _ in range(40000):
  v=rng.random();z=2*rng.random()-1;s=v*z
  # random rotations of positive kinetic A with eigenvalues <=.98
  theta=rng.random()*pi;t=cos(theta);u=sin(theta)
  l1=rng.random()*.98;l2=rng.random()*.98
  a=t*t*l1+u*u*l2;b=t*u*(l1-l2);d=u*u*l1+t*t*l2
  # bound ||2D|| <1-maxeig A ensures positive pencil even at v=1
  w=.999*(1-max(l1,l2));j,k=[rng.uniform(-1,1)*w for i in (0,1)]
  theta=rng.random()*pi;t=cos(theta);u=sin(theta)
  x=t*t*j+u*u*k;y=t*u*(j-k);zz=u*u*j+t*t*k
  X=1-s*s*a+s*z*x;Y=-s*s*b+s*z*y;Z=1-s*s*d+s*z*zz
  small=(X+Z-hypot(X-Z,2*Y))/2
  least=min(least,small)
  T=rng.random()*pi;r=cos(T);q=sin(T)
  R=(r*r*Z-2*r*q*Y+q*q*X)/(X*Z-Y*Y)
  minR=min(minR,R)
  neg=2-(X+Z+hypot(X-Z,2*Y))/2
  viol=max(viol,-neg)
  assert small>0 and R>=.5
  n+=1
 print(n,minR,viol,least,file=out)
with open('slow.txt','w')as out:
 print('v c cone_cosine cutoff min_angular max_angular',file=out)
 for v,c in [(.9,.6),(.99,.9)]:
  x=c/v
  for z in (.01,.001,.0001):
   print(v,c,x,z,1/(1-((x+z)/x)**2),1/(1-((x-z)/x)**2),file=out)
