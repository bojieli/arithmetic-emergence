from measure import *
import cmath
from decimal import Decimal as Q,getcontext
getcontext().prec=55
def dsin(x):
 s=u=x
 for j in range(1,22):
  u=-u*x*x/(2*j*(2*j+1));s+=u
 return s
def dasin(x):
 s=u=x
 for j in range(1,27):
  u=u*x*x*(2*j-1)**2/(2*j*(2*j+1));s+=u
 return s
def gap(n):
 # Recompute the neutral block phase from bond sine squares.
 h=Q('.8')/n
 K=Q('.20890894205034952')
 e=1+Q('.04')*(Q('.2')*Q('84.79318771573914').ln()-Q('.8'))
 m=2+e+1/e
 C=((1+K)*Q('.04')*(m-2)*2*m/Q('.64')).sqrt()
 def freq2(p):
  l=Q(0)
  for s in p:
   t=s*Q('.1')/(n*C)
   l+=4*(K/n**2*dsin(t)**2+(1+K-K/n**2)*dsin(5*t)**2)
  u=Q('.04')*l
  f=Q('.02')*(m-2-u)*(2*m-(m+2)*u+u*u)
  return 2*dasin((l*f/2).sqrt())/h
 t=Q('.2')/n
 p=(Q('.6')*dsin(t),Q('.6')*(1-2*dsin(t/2)**2));k=(Q(0),Q('.4'))
 w=freq2(tuple(x+y for x,y in zip(p,k)));z=freq2(p)+freq2(k)
 return float(dsin(h*w)/(h*w)*4*dsin(h*(w+z)/2)*dsin(h*(w-z)/2)/h**2)
def solve(n,t,T):
 p=shell(n,0,(.6*sin(t),0.,.6*cos(t)),1);k=shell(n,0,(0.,0.,.4),1)
 u=plus(p,k);w=freq(n,0,u[1:]);z=-u[0]
 f=contract(tt(skew(n,k),0),F(n,0,p,u,2))
 D=den(n,0,u)
 r=sin(.8*z/n)/sin(.8*w/n) if n else z/w
 X=f/D*(1+cmath.exp(1j*z*T)*(-cos(w*T)+1j*r*sin(w*T)))
 if n and n<=16:
  h=.8/n;J=round(T/h);force=h*h*f*h*w/sin(h*w)
  a=0;b=force/2
  for j in range(1,J):a,b=b,2*cos(w*h)*b-a+force*cmath.exp(-1j*z*h*j)
  assert abs(b*cmath.exp(1j*z*T)-X)<1e-8*abs(X)
 return X,D
for n in (4,8,16,32,64,128):
 for T in (25.6,25.6*n*n):
  t=.2/n
  a,D=solve(n,t,T);b,Z=solve(0,t,T)
  print(n,T,abs(a),abs(b),abs(a/b-1),abs(D/gap(n)-1))
  assert abs(D/gap(n)-1)<1e-7
