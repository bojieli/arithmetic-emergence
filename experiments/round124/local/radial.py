from math import *
# t=log r, y=r phi. Solve -y''+y'+k exp((3-p)t)y^p=0; y(0)=1, y'(T)=0.
def solve(p,k,T,h):
 n=round(T/h)
 K=[k*h*h*exp((3-p)*i*h) for i in range(n+1)]
 y=[1.]*(n+1);a=-(1+h/2);b=-(1-h/2)
 for _ in range(20):
  u=[0.]*(n+1);v=[0.]*(n+1);v[0]=1.
  for i in range(1,n+1):
   q=K[i]*y[i]**(p-1);l=a if i<n else -2
   d=2+p*q+l*u[i-1]
   u[i]=-b/d;v[i]=((p-1)*q*y[i]-l*v[i-1])/d
  err=0
  for i in range(n,0,-1):
   z=v[i]+(u[i]*y[i+1] if i<n else 0)
   err=max(err,abs(y[i]-z));y[i]=z
  if err<1e-10:break
 else:raise ValueError
 def flux(t):
  i=round(t/h)
  return y[i]-(y[i+1]-y[i-1])/(2*h)
 return [flux(t) for t in (1,5,10,20,40,60)]
with open('radial.txt','w') as out:
 print('p k log_boundary step F_1 F_5 F_10 F_20 F_40 F_60 analytic_limit',file=out)
 for p in (3,5):
  for k in (.01,.1,1):
   for T,h in [(80,.02),(80,.01),(160,.01)]:
    print(p,k,T,h,*solve(p,k,T,h),0 if p==3 else sqrt(6/(3+sqrt(9+12*k))),file=out)
