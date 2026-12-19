from trial import trial
from math import exp,sqrt,log
import json
def solve(f,h,lo=-10,hi=9):
 T=trial(f);M=T['M'];factor=.55 if f<1.1 else 1.;R=T['R']*factor;mu=T['mu']/factor**2
 n=round((hi-lo)/h)+1
 r=[R*exp(lo+i*h) for i in range(n)]
 w=[v**4*h for v in r];w[0]/=2;w[-1]/=2
 L=[0]+[r[i]*r[i-1]/h for i in range(1,n)]
 U=L[1:]+[0]
 a=[sqrt(2*M)*exp(-.5*(v/R)**2)/R**2 for v in r]
 b=[8*(1-exp(-(v/R)**2))/v**2 for v in r]
 def dot(a,b):return sum(x*y*v for x,y,v in zip(a,b,w))
 def grad(x,i):return L[i]*(x[i]-x[i-1])+U[i]*(x[i]-x[(i+1)%n])
 for it in range(35):
  full=[];X=Y=Z=0;D=F=G=J=0
  for i,(x,y,v,l,u) in enumerate(zip(a,b,w,L,U)):
   k=l+u;end=2*r[i]**2 if i==n-1 else 0.
   A=k-v*(y+mu)-l*X;B=-x*v-.5*l*Y;C=.5*(k+3*v*y*y+end)-l*.5*Z
   d=-grad(a,i)+v*x*(y+mu)+l*D
   e=-.5*(grad(b,i)+v*(y**3-x*x)+end*y)+.5*l*F
   g=v*x+l*G;j=.5*l*J
   det=A*C-B*B
   D,F=(C*d-B*e)/det,(-B*d+A*e)/det
   G,J=(C*g-B*j)/det,(-B*g+A*j)/det
   X,Y,Z=u*C/det,-u*B/det,.5*u*A/det
   full.append((X,Y,Z,D,F,G,J))
  # upper diagonal is (u,u/2), making the upper right entry Y/2
  da=[0.]*n;db=da.copy();ma=da.copy();mb=da.copy()
  for i in reversed(range(n)):
   X,Y,Z,D,F,G,J=full[i]
   k=(i+1)%n
   da[i]=D+X*da[k]+.5*Y*db[k];db[i]=F+Y*da[k]+Z*db[k]
   ma[i]=G+X*ma[k]+.5*Y*mb[k];mb[i]=J+Y*ma[k]+Z*mb[k]
  dm=(.5*(M-dot(a,a))-dot(da,a))/dot(ma,a)
  da=[x+dm*m for x,m in zip(da,ma)];db=[x+dm*m for x,m in zip(db,mb)]
  err=max(sqrt(dot(da,da)/M),abs(dm/mu),max(map(abs,db))/max(b))
  if err<2e-11:break
  t=min(1,.35/err)
  a=[x+t*d for x,d in zip(a,da)];b=[x+t*d for x,d in zip(b,db)];mu+=t*dm
 else:raise ValueError((f,h,err,mu))
 K=sum(x*grad(a,i) for i,x in enumerate(a))
 H=.5*sum(x*grad(b,i)for i,x in enumerate(b))+r[-1]**2*b[-1]**2
 V=.25*dot([y*y for y in b],[y*y for y in b]);Q=dot([x*x for x in a],b)
 def inertia(ell,shift=0):
  X=Y=Z=0.;neg=0
  for i,(x,y,v,l,u) in enumerate(zip(a,b,w,L,U)):
   k=l+u+v*(ell*(ell+2)/r[i]**2-shift);end=2*r[i]**2 if i==n-1 else 0.
   A=k-v*(y+mu)-l*X;B=-x*v-.5*l*Y;C=.5*(k+3*v*y*y+end)-l*.5*Z
   det=A*C-B*B
   neg+=1 if det<0 else (2 if A<0 else 0)
   X,Y,Z=u*C/det,-u*B/det,.5*u*A/det
  return neg
 left,right=-.01,.01
 for _ in range(32):
  mid=(left+right)/2
  if inertia(1,mid):right=mid
  else:left=mid
 return dict(radial=inertia(0),slope=2*dot(a,ma),angular2=inertia(2),translation=[left,right],f=f,h=h,lo=lo,hi=hi,steps=it,err=err,mu=mu,mass=dot(a,a),peak=max(a),min_a=min(a),phi=max(b),flux=2*r[-1]**2*b[-1],balance=M-dot(b,[y*y for y in b]),rms=sqrt(dot(a,[v*v*x for v,x in zip(r,a)])/M),K=K,H=H,V=V,Q=Q,E=K+H+V-Q,virial=K-H-2*V)
if __name__=='__main__':
 for f in (2,1.2,1.02,4):print(solve(f,.02))
