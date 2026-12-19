from math import sin,cos,sqrt,prod,pi,fsum
from functools import lru_cache
from itertools import product
from cmath import exp
K=.20890894205034952;C=12*(1+K)
eta=1+.04*(.2*__import__('math').log(84.79318771573914)-.8)
m=2+eta+1/eta
bt=(-(2*m+(m-2)*(m+2))/(2*m*(m-2))+2*m*(m-2)/12)/25
def pmul(x,y):
 r=[0.]*(len(x)+len(y)-1)
 for i,a in enumerate(x):
  for j,b in enumerate(y):r[i+j]+=a*b
 return r
def f(l):return .02*(m-2-l/25)*(2-l/25)*(m-l/25)
def z(l):return 1-l*f(l)
def coeff():
 p=[.02]
 for v in (m-2,2,m):p=pmul(p,[v-C/25,.04])
 r=pmul(p,[-C,1]);r[0]+=2
 return pmul(p,r)
coef=coeff()
assert min(coef)>0
def law(n):
 k=K/n**2;J=1+K-k;b=bt*(J+k/25)**2/J;a=1/12+k/(7500*J)-b
 return k,J,a,b
def metric(n,p):
 k,J,a,b=law(n)
 t=[4*sin(2.5*y)**2 for y in p];s=[sin(5*y)**2 for y in p]
 F=[1+(a+b)*x-b*sum(s)for x in s]
 l=sum(4*k*sin(x/2)**2+J*r*t0 for x,r,t0 in zip(p,F,t))
 return l,[f(l)/8*(k+J*r*(1+2*cos(x)+2*cos(2*x))**2)for x,r in zip(p,F)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
# Use separate real coordinates for real and imaginary parts of bond filters.
def feat(n,p):
 k,J,a,b=law(n);L=[];D=[]
 for i,x in enumerate(p):
  t=4*sin(2.5*x)**2
  y=p[i-1];u=p[i-2]
  for h in [0,1]:
   L.append(sqrt(k)*(cos(x)-1 if not h else sin(x)))
   D.append(sqrt(k)*(cos(x)+1 if not h else sin(x)))
   v=sqrt(J)*(cos(5*x)-1 if not h else sin(5*x))
   w=sqrt(J)*(cos(5*x)+1 if not h else sin(5*x))
   L.extend([v*sqrt(1-2*b),v*sqrt(a)*sin(5*x),v*sqrt(b)*cos(5*y),v*sqrt(b)*cos(5*u)])
   # 4−t(1+a sin²)= (4−t)[1−4a+a(4−t)(4+t)/4].
   D.extend([w*sqrt(1-4*a),sqrt(J*a/2)*(4-t),.5*sqrt(a)*(4-t)*v,
             v*sqrt(b)*sin(5*y),v*sqrt(b)*sin(5*u)])
 l=dot(L,L);r=C-l
 return (l,z(l),L,D,[sqrt(coef[2*i])*r**i for i in range(4)],[sqrt(coef[2*i+1])*r**i for i in range(4)])
def featurevector(n,p):
 l,Z,L,D,even,odd=feat(n,p)
 return [Z]+[x*y for x in L for y in even]+[x*y*w for x in L for y in D for w in odd]
def terms(a,b):
 # exact decomposition of V(a)−V(b) in sums of separable feature factors
 l,z1,L,D,E,O=a;r,z2,M,U,B,A=b
 diff=sub(L,M);do=sub(O,A)
 return z1-z2,[(diff,E),(M,sub(E,B))],[(diff,D,O),(M,sub(D,U),O),(M,U,do)]
def pair(x,y):
 return x[0]*y[0]+sum(dot(a,c)*dot(b,d)for a,b in x[1]for c,d in y[1])+sum(dot(a,d)*dot(b,e)*dot(c,f)for a,b,c in x[2]for d,e,f in y[2])
def pull(n,p,q):
 # p,q are dimensionless lattice phases, used in exp(i(p-q)x).
 h=.2/n;H=4*h
 k=[2*sin((a-b)/2)/h for a,b in zip(p,q)]
 l,g=metric(n,sub(p,q));points={}
 def get(x):
  key=tuple(x)
  if key not in points:points[key]=feat(n,x)
  return points[key]
 J=[0.]*3;V=[[]for _ in k]
 for order in ((0,1,2),(2,1,0)):
  x=list(q)
  for i in order:
   y=x.copy();y[i]=p[i]
   a=x.copy();b=y.copy();d=k[i]
   if abs(d*h)<1e-10:
    # removable equal-coordinate derivative; fourth-order centered formula
    offsets=((1.e-4,4/3),(2.e-4,-1/3))
   else:offsets=((0.,1.),)
   for step,t in offsets:
    if step:
     a[i]=(x[i]+y[i])/2-step;b[i]=a[i]+2*step;d=2*step/h
    u,v=get(b),get(a)
    fac=.5*t/d
    J[i]+=fac*2*(u[1]-v[1])*(-1)/H**2
    V[i].append((fac,terms(u,v)))
   x=y
 A=[[sum(s*t*pair(u,v)for s,u in V[i]for t,v in V[j])/H**2 for j in range(3)]for i in range(3)]
 return k,g,J,A
def raw(n,p,q,curl=True):
 H=.8/n
 k,g,j,A=pull(n,p[1:],q[1:])
 d=[2*sin((p[0]-q[0])/2)/H]+k
 v=[-2*sin((p[0]+q[0])/2)/H]+j
 l=dot(k,[x*y for x,y in zip(k,g)])
 x,y,z=k;X=((0,-z,y),(z,0,-x),(-y,x,0))
 g0=metric(n,(0.,0.,0.))[1][0]
 co=(1 if curl==1 else g0 if curl==2 else 1/g0**3)
 def factor(e,o):
  if curl!=3:return co
  # det(g)^2/(g_e g_o) is a polynomial, including diagonal e=o.
  return co*prod(g[t]**(2-(t==e)-(t==o))for t in range(3))
 r=[[v[i]*v[j]/4 for j in range(4)]for i in range(4)]
 for i in range(3):
  for j in range(3):
   a=A[i][j]/4
   r[0][0]-=k[i]*a*k[j]
   r[i+1][0]+=d[0]*a*k[j]
   r[0][i+1]+=d[0]*a*k[j]
   r[i+1][j+1]+=(-d[0]**2*a+(g[i]*l*(i==j)-g[i]*k[i]*g[j]*k[j])/4)
   if curl:
    r[i+1][j+1]-=sum(factor(e,o)*X[i][e]*(A[e][o]-g[e]*(e==o))*X[j][o] for e in range(3)for o in range(3))/4
 w=prod(((1+2*cos(t)+2*cos(2*t))/5)**2 for t in sub(p[1:],q[1:]))
 # Numerical triangle round-off at zero is immaterial.
 return [[w*x for x in row]for row in r],d,v,w
