import numpy as np
from numpy.polynomial import Polynomial as Polynomial
from fractions import Fraction as F
from scipy.optimize import minimize_scalar
from math import prod,comb,sqrt,pi
laws=['unit','L3','L7']
def weights(law):
 if law=='unit':return {1:F(1)}
 js=range(-1,2) if law=='L3' else range(-3,4)
 w={abs(1-5*j):prod((F(1,5)-k)/(j-k) for k in js if j!=k) for j in js}
 w[5]=F(1,25)
 return w
def symbol(law,p):
 h=0.;d=0.
 for j,w in weights(law).items():
  h+=4*float(w)*np.sin(.5*j*p)**2
  d+=2*j*float(w)*np.sin(j*p)
 return h,d
def axial(law,p):
 h,d=symbol(law,p)
 return abs(d)/(2*np.sqrt(h))
def peak(law):
 if law=='unit':return 0.,1.
 p=np.linspace(1.e-8,pi,65537)
 vals=axial(law,p)
 i=np.argmax(vals)
 u=minimize_scalar(lambda t:-axial(law,t),bounds=[p[i-1],p[i+1]],method='bounded',options={'xatol':1e-15})
 return u.x,-u.fun
def add(p,q):return [x+y for x,y in zip(p+[F(0)]*max(0,len(q)-len(p)),q+[F(0)]*max(0,len(p)-len(q)))]
def scale(p,t):return [x*t for x in p]
def prodpoly(p,q):
 out=[F(0)]*(len(p)+len(q)-1)
 for i,x in enumerate(p):
  for j,y in enumerate(q):out[i+j]+=x*y
 return out
def rational(law,beta=F(1)):
 w={j:(c if j==5 else c*beta) for j,c in weights(law).items()}
 a,b=[F(1)],[F(0),F(1)]
 p=[F(0)]
 for j in range(1,max(w)+1):
  p=add(p,scale(add([F(1)],scale(b,-1)),2*w.get(j,0)))
  a,b=b,add([F(0)]+scale(b,2),scale(a,-1))
 assert sum(p)==0
 q=[sum(p[:i]) for i in range(1,len(p))]
 d=[(i+1)*x for i,x in enumerate(p[1:])]
 return prodpoly([1,1],prodpoly(d,d)),scale(q,4)
def evalat(p,x):
 r=F(0)
 for v in reversed(p):r=r*x+v
 return r
def positive(p):
 n=len(p)-1
 # map [-1,1] to [0,1], then power to Bernstein basis
 v=[sum(p[j]*comb(j,i)*(-1)**(j-i)*2**i for j in range(i,n+1)) for i in range(n+1)]
 b=[sum(v[i]*comb(j,i)/comb(n,i) for i in range(j+1)) for j in range(n+1)]
 def cert(b,depth):
  if min(b)>0:return (1,depth)
  assert depth<70 and max(b)>0
  l=[];r=[]
  while b:
   l.append(b[0]);r.append(b[-1])
   b=[(x+y)/2 for x,y in zip(b,b[1:])]
  u,v=cert(l,depth+1);w,t=cert(r[::-1],depth+1)
  return u+w,max(v,t)
 return cert(b,0)
def certify(law):
 k,u=peak(law)
 x=F(round(np.cos(k)*10**13),10**13)
 lo=F(round(u*1e10)-2,10**10);hi=lo+F(4,10**10)
 A,B=rational(law)
 assert evalat(A,x)>lo**2*evalat(B,x)
 print(law,'denominator positive',positive(B),'bound positive',positive(add(scale(B,hi**2),scale(A,-1))))
 print(law,'k, speed, lower upper, h, quartic, xTrial',k,u,float(lo),float(hi),symbol(law,k)[0],-sum(w*j**4 for j,w in weights(law).items())/12,x)
if __name__=='__main__':
 for law in laws:certify(law)
