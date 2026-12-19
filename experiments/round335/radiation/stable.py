import moving as M
from moving import *
import inspect
def shifted(n,x,r):
 # F(x+r)-F(x) on shell. Evaluate spatial and temporal differences without subtracting nearby cosines.
 a=L.ang(n,x);b=L.ang(n,r)
 h=.8/n;k,J,alpha,beta=law.law(n)
 dt=[4*sin(5*(u+v/2))*sin(2.5*v)for u,v in zip(a[1:],b[1:])]
 dy=[sin(10*(u+v/2))*sin(5*v)for u,v in zip(a[1:],b[1:])]
 y=[sin(5*u)**2 for u in a[1:]]
 dl=0
 for i,(u,v) in enumerate(zip(a[1:],b[1:])):
  A=1+(alpha+beta)*y[i]-beta*sum(y)
  dA=(alpha+beta)*dy[i]-beta*sum(dy)
  dl+=4*k*sin(u+v/2)*sin(v/2)+J*(dt[i]*A+4*sin(2.5*(u+v))**2*dA)
 l=law.metric(n,a[1:])[0]
 prod0=1;diff=0
 for f,df in [(l,dl)]+[(m-l/25,-dl/25)for m in (law.m-2,2,law.m)]:
  diff=diff*(f+df)+prod0*df
  prod0*=f
 return 2*(-2*sin(a[0]+b[0]/2)*sin(b[0]/2)+.02*diff)/h**2
# Use the exact external radiation transfer for denominators.
src=inspect.getsource(legs).replace('f=den(n,a)','f=next(balanced)')
def improved(n,p,q,k,h,R0):
 global balanced
 balanced=iter([shifted(n,q,R0),shifted(n,p,mul(R0,-1))])
 return legs(n,p,q,k,h)
exec(src)
exec(inspect.getsource(M.test).replace('legs(n,p,q,K,B)','improved(n,p,q,K,B,R)').replace('legs(n,k,u,S,H)','improved(n,k,u,S,H,R)'))
def difference(n,a,b,i):
 scale=n*L.c/.2
 return shifted(n,(0.,*mul(a,scale)),(0.,*(scale*(b[i]-a[i]) if t==i else 0. for t in range(3))))
law.difference=difference
exec(inspect.getsource(law.pull).replace('2*(u[1]-v[1])*(-1)/H**2','difference(n,a,b,i)'),law.__dict__)
if __name__=='__main__':
 for n in (4,8,16,32,64):
  elastic,expected=predict(n)
  for j,d in enumerate([(1,2,3),(1,-3,2),(-2,3,1)]):
   for t in (.01,.001,.0001,1e-5,1e-6,1e-7):
    y,w,e=test(n,(None,None,norm(d)),t)
    print(n,j,t,elastic,length(expected),length(y),length(plus(y,expected,-1))/length(expected),w,e)
