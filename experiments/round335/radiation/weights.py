from moving import *
from math import asin
def gradient(n,x):
 a=L.ang(n,x);h=.2/n;H=4*h
 c=sqrt(law.metric(n,(0.,)*3)[1][0])
 k,J,A,B=law.law(n);l=law.metric(n,a[1:])[0]
 y=[sin(5*v)**2 for v in a[1:]];t=[4*sin(2.5*v)**2 for v in a[1:]]
 u=law.m-2-l/25;r=2-l/25;v=law.m-l/25
 g=law.f(l)-l*(r*v+u*v+u*r)/1250
 def dl(i,x):
  return 2*k*sin(x)+10*J*sin(5*x)*(1+(A+B)*y[i]-B*sum(y)+cos(5*x)*((A+B)*t[i]-B*sum(t)))
 return (-2*sin(a[0])/H,*(2*h*g*dl(i,v)/(H*H*c) for i,v in enumerate(a[1:])))
def weight(n,p,mode):
 t=.8*p[0]/n;x=2*sin(t/2)**2
 return [1.,(1+x/6+19*x*x/360)**2,t/sin(t),(1-x/6)**2][mode]
def defect(n,xs,mode):
 a,b,c,d=[mul(gradient(n,x),weight(n,x,mode))for x in xs]
 return mul(plus(plus(c,d),plus(a,b),-1),.25)
def randoms():
 r=random.Random(33587)
 def direction():return norm(tuple(r.gauss(0,1)for _ in range(3)))
 for _ in range(48):
  a,b=direction(),direction()
  while abs(dot(a,b))>=.6:b=direction()
  yield mul(a,.6),mul(b,.9),direction()
def balanced(n,ds):
 w=lambda v:shell(n,0,v,1)
 if ds is None:return list(map(w,vectors(n)))
 p,k,e=ds
 C=mul(plus(p,k),.5);p,k=w(p),w(k)
 def out(x):
  q,u=w(plus(C,e,x)),w(plus(C,e,-x))
  return p[0]+k[0]-q[0]-u[0],q,u
 lo=0.;hi=1.5
 assert out(lo)[0]<0<out(hi)[0]
 for _ in range(57):
  x=(lo+hi)/2
  if out(x)[0]<0:lo=x
  else:hi=x
 assert abs(out(x)[0])<2e-14
 return p,k,*out(x)[1:]
if __name__=='__main__':
 for i,ds in enumerate([None,*randoms()]):
  for n in (4,8,16,32,64):
   xs=balanced(n,ds)
   print(i,n,*(length(defect(n,xs,j))for j in range(4)))
