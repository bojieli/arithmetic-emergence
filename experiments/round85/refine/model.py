from math import sin,acos,log,pi,sqrt,exp
import cmath
def solve(m,C=15):
 # half-cycle with the first zero between consecutive samples
 def shoot(T,b):
  h=T/m
  u=v=x=y=1.
  U=[]
  for i in range(m//2):
   f=.2*log(abs(u))-b
   U.append(u)
   u,v=2*u-v+h*h*f*u,u
   x,y=2*x-y+h*h*(f+C+.2)*x,x
  return u+v,(x-y)/h,U
 T=2*m*sin(pi/(2*m))/sqrt(15.1)
 b=15.1
 for k in range(10):
  x,y,U=shoot(T,b)
  if max(abs(x),abs(y))<2e-13:break
  e=1.e-6
  a,c,_=shoot(T+e,b)
  p,q,_=shoot(T,b+e)
  a,c,p,q=(a-x)/e,(c-y)/e,(p-x)/e,(q-y)/e
  det=a*q-p*c
  T,b=T+(p*y-q*x)/det,b+(c*x-a*y)/det
 x,y,U=shoot(T,b)
 assert max(abs(x),abs(y))<2e-9
 A=exp(5*(1+C-b))
 half=[A*u for u in U+[-z for z in U[::-1]]]
 return half+[-z for z in half],T/m,max(abs(x),abs(y))
def parameters(m):
 orb,h,err=solve(m)
 A=orb[0]
 def mat(l,u,v,w=None):
  du=dv=0.
  for i,x in enumerate(orb):
   f=2+h*h*(.2*log(abs(x))-.8-l)
   r=.2*h*h*w[i]/x if w else 0
   du,dv=f*du-dv+r*u,du
   u,v=f*u-v,u
  return u,v,du,dv
 def phi(l):
  return acos(min(1,(mat(l,1,0)[0]+mat(l,0,1)[1])/2))
 def eig(l):
  a,c,*_=mat(l,1,0);d=mat(l,0,1)[1]
  return (cmath.exp(1j*phi(l))-d)/c
 def proj(z,x,y):return (x-z.conjugate()*y)/(z-z.conjugate())
 target=phi(15)/2
 lo,hi=0.,.01
 for j in range(48):
  v=(lo+hi)/2
  if phi(v)<target:lo=v
  else:hi=v
 L=(lo+hi)/2
 z=eig(15);c=2*proj(z,A,A)
 u,v=z*c,c
 w=[]
 for x in orb:
  w.append(u)
  u,v=(2+h*h*(.2*log(abs(x))-15.8))*u-v,u
 z=eig(L)
 _,_,du,dv=mat(L,z.conjugate(),1,w)
 rate=abs(proj(z,du,dv))/2
 n=round(sqrt(101*pi*pi/L)/10)*10
 def spatial(n):return sin(pi/n)**2+4*sin(5*pi/n)**2
 return dict(m=m,A=A,h=h,err=err,target=target,lambda0=L,N=n,rate=rate,ratio=rate*3e-6/target,time=2*m*h),[(n,spatial(n),eig(spatial(n)),phi(spatial(n))),(3680,spatial(3680),eig(spatial(3680)),phi(spatial(3680)))]
if __name__=='__main__':
 for m in [4,8,16,32,64,128,256]:
  d,p=parameters(m);print(m,*['%.7g'%d[k] for k in ['A','h','err','target','N','rate','ratio']])
