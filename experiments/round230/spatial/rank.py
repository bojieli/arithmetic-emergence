from fractions import Fraction as F
from pathlib import Path
import json,math
def prime(n):
 return n>1 and all(n%i for i in range(2,math.isqrt(n)+1))
def roots(n):
 j=1000000//n
 while True:
  p=1+j*n
  j+=1
  if not prime(p):continue
  for g in range(2,p):
   z=pow(g,(p-1)//n,p)
   if pow(z,n,p)==1 and all(pow(z,n//s,p)!=1 for s in (2,3,5,13) if n%s==0):
    yield p,z
    break
def det(A,p):
 n=len(A)
 t=1
 for j in range(n):
  h=next((k for k in range(j,n) if A[k][j]%p),None)
  if h==None:return 0
  if j!=h:A[j],A[h]=A[h],A[j];t=-t
  w=A[j][j];t=t*w%p
  for k in range(j+1,n):
   x=A[k][j]*pow(w,-1,p)%p
   A[k]=[(a-x*b)%p for a,b in zip(A[k],A[j])]
 return t
def system(d,p=0,z=0):
 n=520*d;T=20*d
 def number(a):
  b=F(a)
  return b.numerator*pow(b.denominator,-1,p)%p if p else float(b)
 def red(x):return x%p if p else x
 def inv(x):return pow(x,-1,p) if p else 1/x
 def cos2(m):return (pow(z,m%n,p)+pow(z,(-m)%n,p))%p if p else 2*math.cos(2*math.pi*m/n)
 K0=number('.20890894205034952');K=red(K0*inv(d*d));H=red(1+K0-K)
 C=12*(1+K0)
 f=[number(a) for a in ['.08804304120602668','-.08773406624564173','-.08773406624564173','.08804304120602668']]
 g=number('.032');h=number('.04')
 E=[1,red((1+h*f[0])**2),red((1+h*f[0])**2),1]
 Z=inv(sum(E)*5*d)
 def apply(b,q):
  return [red(K*(b[i]*v-q[i-1]-q[(i+1)%5])) for i,v in enumerate(q)]
 free=[]
 for r in (1,2):
  for j in range(5):
   b=[red(4-cos2((r*i+j)*(n//5))) for i in range(5)]
   q=u=[1,0,0,0,0];sol=[]
   for t in range(T):
    a=apply(b,q);sol.append(a)
    q,u=[red(2*y-w+h*(f[t%4]*y-x)) for y,w,x in zip(q,u,a)],q
   free.append((b,sol,3-2*r))
 columns=[]
 for m in range(T-2):
  l=red(K*(2-cos2(m))+H*(2-cos2(5*m)))
  c=red(g*(1-l*inv(C)))
  x=y=1;v=[]
  for t in range(T):
   v.append(red(c*x))
   x,y=red(2*x-y+h*(f[t%4]-l)*x),x
  G=red(sum(a*E[t%4] for t,a in enumerate(v))*Z)
  k=[0]*T
  for b,sol,sg in free:
   q=u=[0]*5
   for t in range(T):
    q,u=[red(2*y-w+h*((f[t%4]-l)*y-x+2*v[t]*y0)) for y,w,x,y0 in zip(q,u,apply(b,q),sol[t])],q
    k[t]+=sg*q[0]
  if p:assert all(x%p==0 for x in k[:3])
  columns.append([red(x*inv(5)) for x in k[3:]]+[G])
 return [list(row) for row in zip(*columns)]
if __name__=='__main__':
 out={}
 for d in (1,2,3):
  stream=roots(520*d)
  out[d]=[]
  for _ in range(2):
   p,z=next(stream)
   A=system(d,p,z)
   r=det(A,p)
   print(d,p,z,len(A),r)
   out[d].append(dict(prime=p,root=z,size=len(A),determinant=r))
 Path('rank.json').write_text(json.dumps(out,indent=1))
