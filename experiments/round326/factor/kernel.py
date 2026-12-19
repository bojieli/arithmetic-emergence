import math
from functools import lru_cache
pi=math.pi
@lru_cache(None)
def quad(n):
 nodes=[]
 for i in range(n):
  t=math.cos(pi*(i+.75)/(n+.5))
  for _ in range(9):
   p,y=0,1
   for j in range(1,n+1):p,y=y,((2*j-1)*t*y-(j-1)*p)/j
   der=n*(p-t*y)/(1-t*t)
   t-=y/der
  nodes.append((t,2/((1-t*t)*der**2)))
 return nodes
def integral(f,l,h,n):
 if h<=l:return 0.
 return .5*(h-l)*math.fsum(w*f(.5*(h+l+(h-l)*x)) for x,w in quad(n))
def density(r,w):
 u=abs(r/w)
 if u>=3:return 0.
 return math.exp(-u*u)*(1 if u<=2.5 else (.5+.5*math.cos(2*pi*(u-2.5)))**2)
@lru_cache(None)
def norm(w,n):
 return 4*pi*sum(integral(lambda r:r*r*density(r,w),a*w,b*w,n) for a,b in ((0,2.5),(2.5,3)))
def primitive(r,w,n):
 a=min(2.5,r/w);b=min(3,r/w)
 return .5*w*w*(1-math.exp(-a*a))+integral(lambda x:x*density(x,w),2.5*w,b*w,n)
def derivative(r,s,p,n):
 cuts=[0,2.5*s,3*s]
 cuts+= [a for m in (0,2.5,3) for a in (r-m*p,m*p-r,r+m*p) if 0<a<3*s]
 cuts.sort()
 def f(a):
  high=r+a;low=r-a
  v=high*density(high,p)-low*density(low,p)
  u=primitive(high,p,n)-primitive(abs(low),p,n)
  return a*density(a,s)*(v-u/r)
 return 2*pi/r*sum(integral(f,a,b,n) for a,b in zip(cuts,cuts[1:]))/(norm(s,n)*norm(p,n))
def values(p,x,d,n=12):
 c=x['goals'][str(d)]['value']
 scale=.032**2*p['rho']*p['W']*p['beta']**2/p['alpha']*x['energy']*.5/c
 def integrand(t):
  r=math.sqrt(d*d+t*t*((x['source']-x['probe'])**2+x.get('uy',0.)**2))
  return d/r*derivative(r,x['ws'],x['wp'],n)
 a=2*integral(integrand,0.,4.,n)*scale/p['alpha']
 b=[]
 for i in [1,2]:
  def delta(k):
   q,s=x[k]
   return q[i]/q[0]-s[i]/s[0]
  b.append(a/p['nu'][i]*delta('emission')*delta('reception'))
 return b
