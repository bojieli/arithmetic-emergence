from math import *
from pathlib import Path
from fractions import Fraction as F
import json
delta=(1.01**.25-1)*19/81
def shifted(j,m):return min(j%m,(-j)%m)
def check(m):
 # Exact on-character support of the modulated Fejer test kernel.
 N=m//2
 miss=floor(delta*m/2)
 R=N-miss-1
 h=N-R
 assert h>0 and h>delta*m/2
 for k in range(1-h,h):
  for sign in (-1,1):assert shifted(sign*N+k,m)>R
 E=[]
 for s in range(1,m):
  u=2-2*cos(2*pi*s/m)
  p=1-u+u*u/5
  b=(sin(5*pi*s/m)/(5*sin(pi*s/m)))**2
  assert abs(b-p*p)<1.e-11
  exact=sin(pi*s)/(m*sin(pi*s/m))
  E.append((p,b,abs(exact)))
 rec=dict(minimum_range=N-miss,exact_range=N,linear_min=min(x[0] for x in E),linear_max=max(x[0] for x in E),
  squared_max=max(x[1] for x in E),exact_error=max(x[2] for x in E),squared_pass=max(x[1] for x in E)<delta)
 print(m,N-miss,N,rec['linear_min'],rec['squared_max'])
 return rec
if __name__=='__main__':
 assert (1+F(81,19)*F(5842334,10**10))**4<F(101,100)<(1+F(81,19)*F(5842335,10**10))**4
 print(delta,2/delta)
 # polynomial P(U), U=2-Z-Z^-1, indexed by powers -2,...,2
 U={-1:-1,0:2,1:-1}
 assert all((5*(k==0)-5*U.get(k,0)+sum(U[x]*U.get(k-x,0) for x in U))==1 for k in range(-2,3))
 out={m:check(m) for m in (5,6,7,11,31,127,509,1021,2039,3423,3424,4093)}
 Path('range.json').write_text(json.dumps(out,indent=1))
