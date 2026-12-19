from decimal import Decimal as D,localcontext
from functools import cache
from reach import reach
import json,gc
def value(W,flip,strength,height,steps,prec):
 with localcontext() as ctx:
  ctx.prec=prec
  K=D('.20890894205034952');C=12*(1+K);k=K/64;J=1+K-k
  r=1+D('.04')*(D('.2')*D('84.79318771573914').ln()-D('.8'))
  gam=D(str(strength));h=D(str(height));dt=D('.025')
  g=(D(1),r,r,D(1))
  def project(x,y,w):
   turn,w=divmod(w+W//2,W)
   return (abs((x+10*turn*flip+10)%20-10),abs((y+5)%10-5),abs(w-W//2))
  @cache
  def nbr(i,a):
   x,y,w=i
   return (project(x+a,y,w),project(x-a,y,w),project(x,y+a,w),project(x,y-a,w),project(x,y,w+a),project(x,y,w-a))
  def L(f,n,i):
   z=f(n,i)
   return k*sum(z-f(n,j)for j in nbr(i,1))+J*sum(z-f(n,j)for j in nbr(i,5))
  @cache
  def state(n,i):
   if n==0:return (h if i==(0,0,0) else D(0)),D(0)
   m=n-1;v,p=state(m,i);gn=g[m%4]
   f=source(m,i)-L(source,m,i)/C-L(u,m,i)
   p+=dt*gn*gn*(64 if m else 32)*f
   return v+dt*p/(gn*g[n%4]),p
  def u(n,i):return state(n,i)[0]
  @cache
  def filtered(n,i):
   v=u(n,i)-L(u,n,i)/C
   t=g[n%4]*v
   y=1/(1+t*t).sqrt()
   return v,t*y,g[n%4]*y**3
  @cache
  def source(n,i):
   v,b,d=filtered(n,i)
   out=-g[n%4]**4*v**5/4096
   if gam:
    for a,weight in [(1,4*k/5),(4,k/5)]:
     z=0
     for j in nbr(i,a):
      x,y,_=filtered(n,j);diff=v-x
      z+=diff*(b+y+d*diff/2)
     out+=gam*weight*z
   return out
  ans=[u(n,(0,0,0))for n in range(steps+1)]
  for fn in (state,filtered,source,nbr):fn.cache_clear()
  return ans
def compare(W,gam,h,prec):
 n=reach(W,'full' if gam else 'six')
 l=value(W,0,gam,h,n,prec);r=value(W,1,gam,h,n,prec)
 assert all(x==y for x,y in zip(l[:-1],r[:-1]))
 return n,l[-1]-r[-1]
if __name__=='__main__':
 for W,gam in [(10,0),(14,.032),(12,.032),(20,.032),(28,.032),(42,.032),(56,.032),(20,0),(30,0),(40,0)]:
  for h in [1,.1]:
   prec=120 if gam else 220
   n,z=compare(W,gam,h,prec)
   _,z2=compare(W,gam,h,prec+80)
   print(W,gam,h,n,z,z2,flush=True)
   assert abs(z-z2)<=abs(z2)*D('1e-14')
