"""D=2 pure charge, twist q=1, counter norm one. Fixed refinement n=2."""
import sys,math
from math import pi,cos,sin
sys.path.insert(0,'../../round117/species')
from eig import harper
K=.20890894205034952
n=2
J=(1+K)*n*n-K
b=1+.04*(.2*math.log(84.79318771573914)-.8)
g=[1,b,b,1]
def response(lam):
 x=(.2/n)**2*lam
 A=1+b-x;B=1+1/b-x
 q=.5*x*(b+1/b-x)*(A*B+A+B)
 u,p=1.,0.
 for j in range(4):
  p-=x*g[j]**2*u;u+=p/(g[j]*g[(j+1)%4])
 return (1+(u-1+q)**2/(q*(2-q)))*2*q*(2-q)/(lam*lam)
def inputs(M):
 for i in range(M//2+1):
  yield 2*pi*i/(5*M),1 if i==0 or 2*i==M else 2
def evaluate(L):
 N=5*n*L
 m=N//5
 lo=1e99;count=0;parts=[]
 for x,a in inputs(m):
  for y,d in inputs(m):
   shift=4*J*(sin(2.5*x)**2+sin(2.5*y)**2)
   vals,_=harper(1,x,y)
   for v in vals:
    lam=1.5*(K*(4-v)+shift)
    lo=min(lo,lam)
    parts.append(5*a*d*response(lam))
    count+=5*a*d
 assert count==N*N
 return lo,math.fsum(parts)/(L*L)
for L in [4,8,16,32,64,128,256]:print(L,*evaluate(L),flush=True)
