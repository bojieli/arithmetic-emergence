from math import *
from pathlib import Path
import json,sys
K0=.20890894205034952
C=12*(1+K0)
gamma=.032
pairs={'coarse':(600,1),'middle':(1200,2),'weaker':(600,1),'wide':(800,1),'wider':(1300,2)}
def trials(key):
 return [(b,m,s) for b in ([16,-16] if key=='coarse' else [16]) for m in (1,0) for s in (1,-1)]
def fp(t):return -.8+.2*log(35.209983648649875 if t%4 in (1,2) else 84.79318771573914)
soft=[1,1+.04*fp(0),1+.04*fp(0),1]
def prep(d):
 cell=[1.]*5
 for i in range(400):
  q=[cell[(j-1)%5]+cell[(j+1)%5]+(4+2*cos(2*pi*j/5))*cell[j] for j in range(5)]
  cell=[x/q[0] for x in q]
 lam=K0*(8-q[0])/d**2
 a,b,u,v=1.,0.,0.,1.
 for t in range(4):
  f=2+.04*(fp(t)-lam)
  a,b,u,v=f*a-u,f*b-v,a,b
 theta=acos((a+v)/2)
 return (cos(theta)-a)/b,-sin(theta)/b,cell
def dispersion(d,carrier):
 a=.2/d;K=K0/d**2;H=1+K0-K
 def omega(k):
  l=2*(K*(1-cos(k*a))+H*(1-cos(k*5*a)))
  x,y,v,w=1,0,0,1
  for t in range(4):
   g=2+.04*(fp(t)-l);x,y,v,w=g*x-v,g*y-w,x,y
  return acos(.5*(x+w))/(4*a)
 v=(omega(carrier+1.e-5)-omega(carrier-1.e-5))/2.e-5
 return omega(carrier)/carrier,v
if __name__=='__main__':
 key=sys.argv[1];n,d=pairs[key]
 re,im,cell=prep(d)
 print(n,d,.016 if key=="weaker" else .032)
 print(len(trials(key)),re,im,*cell,*(x for row in trials(key) for x in row))
