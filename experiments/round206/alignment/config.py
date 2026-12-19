from math import *
from pathlib import Path
import json,sys
from functools import lru_cache
K=.20890894205034952
fp=lambda i:-.8+.2*log(35.209983648649875 if i%4 in (1,2) else 84.79318771573914)
e=[1,1+.04*fp(0),1+.04*fp(0),1]
keys=dict(validation=(40,.2),center=(36,0.),fine=(36,-.0027),lattice=(36,-.4),stress=(36,1.3))
def trials(key):
 return [(1,1),(1,-1),(1,0)]+([(0,1),(0,-1)] if key=='center' else [])
if __name__=='__main__':
 key=sys.argv[1];dist,delta=keys[key]
 s=[1.]*5
 for _ in range(400):
  v=[s[(i+1)%5]+s[i-1]+(4+2*cos(2*pi*i/5))*s[i] for i in range(5)]
  s=[x/v[0] for x in v]
 l=K*(8-v[0]);a,b,c,d=1.,0.,0.,1.
 for j in range(4):
  f=2+.04*(fp(j)-l)
  a,b,c,d=f*a-c,f*b-d,a,b
 theta=acos((a+d)/2)
 print(600,1)
 print(len(trials(key)),(cos(theta)-a)/b,-sin(theta)/b,*s,dist,delta,*(x for row in trials(key) for x in row))
