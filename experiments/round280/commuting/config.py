from math import *
from pathlib import Path
import json,sys
K0=.20890894205034952
C=12*(1+K0)
gamma=.032
from derive import linear
pairs={f'{k}{d}':(600*d,d) for d in (1,2) for k in ('matched','untuned','flat')}
def trials(key):
 return [(1,1),(1,-1)]+([(1,0),(0,1),(0,-1),(4,1),(4,-1)] if key=='matched1' else [])
def fp(t):return -.8+.2*log(35.209983648649875 if t%4 in (1,2) else 84.79318771573914)
soft=[1,1+.04*fp(0),1+.04*fp(0),1]
def prep(d,key):
 Kx,cell,eigen,mh=linear(key[:-1])
 if not eigen:return 1.,0.,cell
 lam=eigen/d**2
 a,b,u,v=1.,0.,0.,1.
 for t in range(4):
  f=2+.04*(fp(t)-lam)
  a,b,u,v=f*a-u,f*b-v,a,b
 theta=acos((a+v)/2)
 return (cos(theta)-a)/b,-sin(theta)/b,cell
if __name__=='__main__':
 key=sys.argv[1];n,d=pairs[key]
 re,im,cell=prep(d,key)
 print(n,d,linear(key[:-1])[0])
 print(len(trials(key)),re,im,*cell,*(x for row in trials(key) for x in row))
