from math import *
c=8/81
C=3**(-.2)*(4/9)**.3
print('D5 C, sqrt(cC), required L at g=1',C,sqrt(c*C),((4/3)/sqrt(c*C))**(5/6))
for D in [2,3]:
 for g in [1,.125,.015625]:
  R=64/g**2
  T=D/(2*R**2)
  H=R**(D-5)*D*gamma(D/2)/8
  V=R**(D-9)*gamma(D/2)/(12*3**(D/2))
  M=g*R**(-1.5)*(2/3)**(D/2)
  E=T+H+V-M
  assert E<0
  print(D,g,R,T,H,V,M,E)
for D,a in [(4,1),(5,2)]:
 for L in [32,78]:
  R=3
  E=D/(2*R**2)+L**(3-D)*gamma(D/2)*(D*R**(D-2)*a*a/8+R**D*a**6/(12*3**(D/2)))-a*(2/3)**(D/2)
  print(D,L,R,a,E)
  assert E<0
t=3/(2*12**2);h=gamma(1.5)*3*12/8/15**2;v=gamma(1.5)*12**3/(12*3**1.5*15**6);m=(2/3)**1.5/15
print('D3 trial upper coefficient',t+h+v-m)
assert t+h+v-m<-.008
