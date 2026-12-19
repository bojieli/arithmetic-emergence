import stencil as st
from math import sin,cos,sqrt,hypot,pi,tau
import random
K=st.kap;B=st.B;D=st.lattice.D
def slope(l):
 u=l/25
 Q=(st.m-2-u)*(2*st.m-(st.m+2)*u+u*u)
 return .4*(st.m-2*u)*(st.m-2-st.m*u+u*u)/sqrt(Q*(4-u*Q))
def allmodes(e,p,charged):
 k=K*e*e;J=B-k
 a,b=st.ab(e);l,d,f=st.higher(e)
 F=st.factors(e,p)
 T=[4*sin(2.5*x)**2 for x in p]
 S=[sin(5*x)**2 for x in p]
 v=J*sum(x*y for x,y in zip(T,F))
 g=[]
 for i in range(3):
  fp=1-.5*T[i]
  grad=F[i]+T[i]*(l*S[i]+(a+l*T[i])*fp)
  for j in range(3):
   if j!=i:grad+=T[j]*fp*(-b-2*d*S[i]+f*S[3-j-i])
  g.append(10*J*sin(5*p[i])*grad)
 yield 0,0,v+k*sum(4*sin(.5*x)**2 for x in p),[t+2*k*sin(x)for t,x in zip(g,p)]
 if not charged:return
 for r in (1,2):
  for i,t in enumerate(st.core.cell(r,*p[:2])[0]):
   x=4-t;der=5*x**4-30*x*x+15-10*cos(tau*r/5)
   yield r,i,v+k*(t+4*sin(p[2]*.5)**2),[g[j]+(10*k*sin(5*p[j])/der if j<2 else 2*k*sin(p[j]))for j in range(3)]
def run():
 rng=random.Random(316)
 print('n modes max_neutral max_charged max_feature_error max_density_error max_metric_error max_fd_error max_transfer_error')
 for n in (1,2,4,8,32,128):
  e=1/n
  v=sqrt((B-.96*K*e*e)*D)
  errs=[0.]*7;N=0
  for j in range(5500):
   if j<1000:p=[(j+1)*pi/1000]*3
   elif j<2000:p=[(j-999)*pi/1000,0,0]
   else:
    scale=10**rng.uniform(-4,.5)if j%2==0 else pi
    p=[scale*rng.uniform(-1,1)+(rng.randint(-2,2)*tau/5 if j%4==0 else 0)for i in range(3)]
   for r,idx,l,g in allmodes(e,p,j%11==0):
    N+=1
    ratio=slope(l)*hypot(*g)/(4*v*sqrt(l))
    errs[int(r!=0)]=max(errs[int(r!=0)],ratio)
    if j%110==0:
     val,theta,u=st.features(r,idx,e,p)
     errs[2]=max(errs[2],abs(val-l))
     errs[3]=max(errs[3],abs(1-sum(abs(z)**2 for z in u)))
     A,_,_,B1=st.core.clock(l,0)
     errs[6]=max(errs[6],abs(.5*(A+B1)-cos(theta)))
     if not r:
      d=st.lattice.skew(n,(0,*[x*st.lattice.c/(.2*e)for x in p]))
      errs[4]=max(errs[4],abs((.8*e*hypot(*d))**2-4*sin(.5*theta)**2))
     for i in range(3):
      dx=1e-6
      left,right=[st.features(r,idx,e,[v+step*dx*(q==i)for q,v in enumerate(p)])[0] for step in (-1,1)]
      errs[5]=max(errs[5],abs(g[i]-(right-left)/(2*dx)))
  print(n,N,*['%.11g'%x for x in errs])
  assert max(errs[2:])<1e-6
if __name__=='__main__':run()
