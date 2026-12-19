from math import sqrt,cos,sin,pi,tau,asin,hypot
from cmath import exp
from functools import lru_cache
from array import array
from eig import solve,put
K=.20890894205034952
eta=1+.04*(.2*__import__('math').log(84.79318771573914)-.8)
G=(1+eta,1+1/eta,1+1/eta,1+eta)
@lru_cache(8192)
def cell(r,x,y):
 a=array('d',[0])*(2*25)
 for i in range(5):
  put(a,5,i,i,4-2*cos(y+tau*r*i/5))
  for j in (1,-1):put(a,5,i,(i+j)%5,-exp(1j*j*x))
 return solve(a,5,True)
def clock(l,phase):
 a,b,c,d=1.,0.,0.,1.
 for j in range(4):
  x=G[(phase+j)%4]-.04*l
  a,b,c,d=x*a-c,x*b-d,a,b
 return a,b,c,d
def shape(l):
 t=.04*l;m=2+eta+1/eta
 f=.02*(m-2-t)*(2*m-(m+2)*t+t*t)
 z=1-l*f
 theta=2*asin(sqrt(l*f*.5))
 root=sqrt(f*(1+z))
 return z,theta,root
def norm(l,phase=0):
 B=clock(l,phase)[1];z,t,_=shape(l)
 return sqrt(-4/B*(t/sin(t)if t else 1))
def free(l,phase,x,p,h):
 a,b,c,d=clock(l,phase)
 _,t,_=shape(l)
 return (t/sin(t)if t else 1)*(c*abs(x)**2+(d-a)*(x*p.conjugate()).real-b*abs(p)**2)/(8*h*h)
def features(r,band,e,p):
 x,y,w=p
 k=K*e*e;J=1+K-k
 v=[]
 if r:v.append(sqrt(k*cell(r,x,y)[0][band]))
 for i,t in enumerate(p):
  for step,weight in [(1,k),(5,J)]:
   if r and i<2 and step==1:continue
   for u in (-step,step):v.append(sqrt(weight/2)*(exp(1j*u*t)-1))
 l=sum(abs(a)**2 for a in v)
 z,t,f=shape(l)
 return l,t,[z]+[q*f for q in v]
def mode(r,b,e,u,sign=1):
 l,t,_=features(r,b,e,u)
 return (-sign*t,*u)
def delta(r,b,e,p,q):
 # p and q are spatial, compute vector increments from -q to p.
 d=.2*e;H=4*d
 def fe(a):
  l,t,V=features(r,b,e,a)
  return [4*sin(t/2)**2/H**2]+V
 start=[-s for s in q]
 v=fe(start);w=fe(p)
 dif=[a-z for a,z in zip(w,v)]
 J=[[0j]*3 for _ in v]
 for order in ((0,1,2),(2,1,0)):
  x=start[:];a=v
  for i in order:
   k=2*sin(.5*(p[i]+q[i]))/d
   x[i]=p[i]
   nxt=fe(x)
   if abs(k*d)>1e-9:
    u=nxt;lo=a
   else:
    # periodic and smooth. Exact zero-transfer derivative is approximated only in code.
    mid=x[:];mid[i]=p[i]-d*k/2
    hi=mid[:];le=mid[:];hi[i]+=2e-6;le[i]-=2e-6
    u=fe(hi);lo=fe(le);k=4e-6/d
   for t,(f,g) in enumerate(zip(u,lo)):J[t][i]+=.5*(f-g)/k
   a=nxt
 return dif,J
def kernel(r,b,e,p,q):
 d=.2*e;H=4*d
 k=[2*sin((x+y)/2)/s for x,y,s in zip(p,q,(H,d,d,d))]
 diff,J=delta(r,b,e,p[1:],q[1:])
 j=[-2*sin((p[0]-q[0])/2)/H]+[x.real for x in J[0]]
 T=[[x*y/4 for y in j] for x in j]
 U=[[x]+[-k[0]*v for v in row]for x,row in zip(diff[1:],J[1:])]
 A=[[-sum((u[i]*u[m].conjugate()).real for u in U)/(4*H**2) for m in range(4)]for i in range(4)]
 S=[[x+y for x,y in zip(t,a)]for t,a in zip(T,A)]
 defect=diff[0]-4*(sin(p[0]/2)**2-sin(q[0]/2)**2)/H**2
 return S,k,A,j,defect
