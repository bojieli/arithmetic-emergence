import sys
sys.path.insert(0,'../../round250/stress')
import core
from continuum import *
from math import sin,cos,prod
from cmath import exp
from functools import lru_cache
cache=lru_cache(None)
kap=core.K
D=core.shape(0)[2]**2/.64
c=sqrt((1+kap)*D)
def mass(r):return D*kap*core.cell(r,0.,0.)[0][0]if r else 0
def ang(n,p):return (.8*p[0]/n,*mul(p[1:],.2/(n*c)))
@cache
def freq(n,r,p):
 if not n:return sqrt(dot(p,p)+mass(r))
 return core.features(r,0,1/n,mul(p,.2/(n*c)))[1]*n/.8
def shell(n,r,p,sign):return (-sign*freq(n,r,p),*p)
def den(n,r,p):
 a=freq(n,r,p[1:]);x=p[0]
 if not n:return a*a-x*x
 H=.8/n;w=sin(H*a)/(H*a)
 return w*4*sin(.5*H*(a+x))*sin(.5*H*(a-x))/H**2
def near(n,a):
 if not n:return a
 return tuple(sin(z)*n/(.8 if not i else .2/c) for i,z in enumerate(ang(n,a)))
def avg(n,k,h):
 if not n:return h
 z=ang(n,k)
 return mtx(lambda i,j:h[i][j]*(1 if i==j else cos(.5*z[i])*cos(.5*z[j])))
@cache
def metric(n,p):
 if not n:return (1,1,1,1)
 g=kap/n**2;J=1+kap-g
 t=mul(p,.2/(n*c));l=core.features(0,0,1/n,t)[0]
 u=.04*l;m=2+core.eta+1/core.eta
 f=.02*(m-2-u)*(2*m-(m+2)*u+u*u)
 return (1,*(sqrt(f/8*(g+J*(1+2*cos(y)+2*cos(2*y))**2))for y in t))
def skew(n,p):
 if not n:return p
 G=metric(n,p[1:])
 return tuple(2*sin(z/2)*G[i]*n/(.8 if not i else .2)for i,z in enumerate(ang(n,p)))
@cache
def cell(n,r,p):
 if not r:return (1,)
 vec=core.cell(r,*mul(p[:2],.2/(n*c)))[1][0]
 phase=abs(vec[0])/vec[0]
 return tuple(x*phase for x in vec)
def form(n,r,p,q):
 if not n:return 1
 return sum(a*b.conjugate()for a,b in zip(cell(n,r,p[1:]),cell(n,r,q[1:])))
@cache
def onshell(n,r,p,q):
 a=ang(n,p);b=ang(n,q);k=plus(p,q,-1)
 T=core.kernel(r,0,1/n,a,mul(b,-1))[0]
 d=skew(n,k);G=metric(n,k[1:]);L=dot(d[1:],d[1:])
 w=prod(((1+2*cos(t)+2*cos(2*t))/5)**2 for t in ang(n,k)[1:])*form(n,r,p,q)
 return mtx(lambda i,j:w*(T[i][j]/(G[i]*G[j])+(((i==j)*L-d[i]*d[j])/4 if i*j else 0.)))
def modes(n,r,p,direction):
 a=freq(n,r,p[1:]);h=.8*direction/n
 for t in (1,-1):
  y=-t*a
  b=(exp(1j*p[0]*h)-exp(-1j*y*h))/(2j*sin(y*h))
  if abs(b)>1e-13:yield (y,*p[1:]),b
def F(n,r,p,q,sym=False):
 if not n:return vertex(p,q,mass(r))
 if sym==2:
  f=F(n,r,p,q,False);g=F(n,r,p,q,True)
  return mtx(lambda i,j:f[i][j] if (i==0)!=(j==0) else g[i][j])
 total=scale(eta,0)
 for direction in ((1,-1)if sym else (1,)):
  for x,a in modes(n,r,p,direction):
   for y,b in modes(n,r,q,direction):
    v=onshell(n,r,x,y)
    off=exp(.4j*(x[0]-y[0]-p[0]+q[0])/n)
    total=add(total,mtx(lambda i,j:v[i][j]*(off if (i==0)!=(j==0) else 1)),a*b.conjugate())
 return scale(total,.5 if sym else 1)
