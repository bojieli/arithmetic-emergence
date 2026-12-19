"""Independent periodic scalar detector identity in one dimension."""
import math,cmath
n=93;dt=.125;omega=.537;alpha=1.000009;beta=1.00177;W=1.209;mass=.289
E=[(k,(4/3 if abs(k)==1 else -1/12)) for k in (-2,-1,1,2)]
def inner(a,b):return sum(x.conjugate()*y for x,y in zip(a,b)).imag
def grad(a):return [(8*(a[(i+1)%n]-a[i-1])-(a[(i+2)%n]-a[i-2]))/12 for i in range(n)]
def A(z):
 return [alpha*(W*sum(w*(z[(i+k)%n]-x) for k,w in E)-mass*x) for i,x in enumerate(z)]
def advance(z,prev,force=None):
 return [2*x-y+dt*dt*(f+(0 if force is None else beta*force[i])) for i,(x,y,f) in enumerate(zip(z,prev,A(z)))]
def test(N,spatial):
 z=[cmath.exp(.18j*i)*math.exp(-.5*((i-43)/7)**2) for i in range(n)]
 g=[z,[x*(1-1j*omega*dt)+.5*dt*dt*f for x,f in zip(z,A(z))]]
 for j in range(1,N):g.append(advance(g[-1],g[-2]))
 m=[[math.cos(.173*i-.034*j)+math.sin(.094*i+.073*j) for i in range(n)] for j in range(N+1)]
 def F(j):
  if not spatial:return [x*t for x,t in zip(g[j],m[j])]
  return [sum(w*(m[j][i]+m[j][(i+k)%n])*(x-g[j][(i+k)%n]) for k,w in E) for i,x in enumerate(g[j])]
 r=[.5*beta*dt*dt*x for x in F(0)];old=[0]*n
 for j in range(1,N):r,old=advance(r,old,F(j)),r
 direct=inner(r,grad(g[N]))+inner(g[N],grad(r))
 h=[dt*x for x in grad(g[N])];last=[0]*n
 y=g[N-1];before=g[N];x=0.
 for j in range(N-1,-1,-1):
  if spatial:
   z=sum(m[j][i]*w*((u-y[(i+k)%n]).conjugate()*(h[i]-h[(i+k)%n])).imag for i,u in enumerate(y) for k,w in E)
  else:z=inner([v*t for v,t in zip(y,m[j])],h)
  x+=2*beta*dt*(.5 if j==0 else 1)*z
  h,last=advance(h,last),h;y,before=advance(y,before),y
 return abs(x-direct)/max(1,abs(direct))
if __name__=='__main__':
 e=max(test(nstep,kind) for nstep in (2,17,64,128) for kind in (False,True))
 assert e<1e-11,e
 print('Maximum normalized discrepancy',e)
