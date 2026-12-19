"""Fixed implicit left action on functions. Positive momentum gives exp(+i k) for f(n+1)."""
from math import sqrt,sin,cos,tau
from cmath import exp,phase
from random import Random
from itertools import product
from collections import defaultdict
import json
R=range(5);b=tau/5
def e(x):return exp(1j*x)
def dot(a,c):return sum(x.conjugate()*y for x,y in zip(a,c))
def mv(A,x):return [sum(c*y for c,y in zip(row,x))for row in A]
def columns(A):return list(zip(*A))
def mm(A,B):return [mv(columns(B),r) for r in A]
def adj(A):return [[x.conjugate()for x in v]for v in columns(A)]
def eye():return [[float(i==j)for j in R]for i in R]
def diagonal(x):return [[v*int(i==j)for j in R]for i,v in enumerate(x)]
def diff(A,B):return max(abs(x-y)for u,v in zip(A,B)for x,y in zip(u,v))
def shiftmatrix(r):
 X=[[int((i+1)%5==j)for j in R]for i in R]
 Z=diagonal([e(r*b*i)for i in R])
 return X,Z
def cell(r,x,y):
 A=eye()
 for i in R:
  A[i][i]=4-2*cos(y+r*b*i)
  for h in (-1,1):A[i][(i+h)%5]=-e(h*x)
 return A
def coin(r,x,y):
 X,Z=shiftmatrix(r)
 F=[[e(x)*X[i][j]+e(y)*Z[i][j]for j in R]for i in R]
 return [[4*(i==j)-F[i][j]-F[j][i].conjugate()for j in R]for i in R]
def coarse(r,x,y):
 # Hopping across a cell boundary carries exp(5 i x). All intra-cell links are plain.
 A=eye()
 for a in R:
  A[a][a]=4-sum(e(h*y)*e(h*b*r*a)for h in (-1,1))
  for h in [-1,1]:A[a][(a+h)%5]=-e(5*x*((a+h)//5))
 return A
def rotation(A,i,j,c,s,d):
 for row in A:
  u,v=row[i],d*row[j]
  row[i],row[j]=c*u-s*v,s*u+c*v
def eig(A):
 # Jacobi diagonalization of a 5x5 Hermitian matrix, no LAPACK dependency.
 B=[r[:]for r in A];V=eye()
 for it in range(150):
  t,i,j=max((abs(B[i][j]),i,j)for i in R for j in range(i+1,5))
  if t<3e-15:break
  d=B[i][j].conjugate()/t
  a=(B[j][j]-B[i][i]).real/(2*t)
  u=(1 if a>=0 else -1)/(abs(a)+sqrt(1+a*a))
  c=1/sqrt(1+u*u);s=u*c
  rotation(V,i,j,c,s,d);rotation(B,i,j,c,s,d)
  for k in R:
   x,y=B[i][k],d.conjugate()*B[j][k]
   B[i][k],B[j][k]=c*x-s*y,s*x+c*y
 else:raise ArithmeticError('Jacobi')
 ev=sorted((B[i][i].real,v)for i,v in enumerate(columns(V)))
 assert diff(mm(adj(V),V),eye())<1e-12
 return ev
def finite():
 rng=Random(2810401)
 N,Y,W=3,10,10
 sites=list(product(range(N),range(Y),range(W),R,R))
 v={p:rng.uniform(-1,1)for p in sites}
 err=0
 for q in [1,2,-1,-2]:
  for d in [1,5]:
   for axis in range(3):
    for h in [d,-d]:
     for n,y,w,a,z in sites:
      x=5*n+a
      # Actual scalar covering graph
      x1=(x+h*(axis==0))%(5*N)
      y1=(y+h*(axis==1))%Y
      w1=(w+h*(axis==2))%W
      z1=(z+q*x*h*(axis==1))%5
      raw=v[x1//5,y1,w1,x1%5,z1]
      # Commuting Bravais shifts and fixed local routing, independent of cell n
      if axis==0:ctl=v[(n+(a+h)//5)%N,y,w,(a+h)%5,z]
      elif axis==1:ctl=v[n,(y+h)%Y,w,a,(z+h*q*a)%5]
      else:ctl=v[n,y,(w+h)%W,a,z]
      err=max(err,abs(raw-ctl))
 return len(sites),err
def rect(x,y,w,h,n):
 p=[(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]
 return [(a+(u-a)*i/n,c+(v-c)*i/n)for (a,c),(u,v) in zip(p,p[1:])for i in range(n)]
def phaseprod(states,sew):
 out=1+0j;minimum=1.
 for u,v in zip(states,states[1:]+[[e(-sew*a)*x for a,x in enumerate(states[0])]]):
  z=dot(u,v)
  minimum=min(minimum,abs(z));out*=z/abs(z)
 return out,minimum
def run():
 rng=Random(2810402);errors=defaultdict(float)
 def measure(key,val):errors[key]=max(errors[key],abs(val))
 def randomphase(v):
  z=e(tau*rng.random())
  return [x*z for x in v]
 def solve(r,points,sew):
  tracks=[[[]for _ in range(3)]for j in R]
  energies=[]
  for x,y in points:
   A=cell(r,x,y);B=coarse(r,x,y);C=coin(r,x,y)
   E=diagonal([e(a*x)for a in R])
   measure('internal',diff(A,C))
   measure('coarse',diff(mm(mm(E,A),adj(E)),B))
   a=eig(A);c=eig(B)
   energies.extend(l for l,u in a)
   for j,((l,u),(m,v))in enumerate(zip(a,c)):
    measure('residual',max(abs(a-l*b)for a,b in zip(mv(A,u),u)))
    measure('eigenvalues',l-m)
    w=mv(adj(E),v)
    measure('projector',max(abs(u[i]*u[k].conjugate()-w[i]*w[k].conjugate())for i,k in product(R,repeat=2)))
    for state,vs in zip(tracks[j],[u,w,v]):state.append(randomphase(vs))
  result=[]
  for j,t in enumerate(tracks):
   (z,m),(zp,mp),(zc,mc)=[phaseprod(u,k)for u,k in zip(t,[sew,sew,0])]
   measure('phase',z-zp);measure('bare_difference',z-zc)
   result.append((z,zc,min(m,mp,mc)))
  return result,energies
 loops=[('square',rect(.04,.09,.39,.67,12),0),('rectangle',rect(-.14,.72,.46,.33,14),0),
        ('cycle',[(.127+b*i/80,.36)for i in range(80)],b),('cycle_zero',[(b*i/80,0.)for i in range(80)],b)]
 examples=[];sign=[];visibility=[];operator=[]
 for r in (1,2):
  X,Z=shiftmatrix(r)
  P=mm(mm(X,Z),mm(adj(X),adj(Z)))
  measure('commutator',diff(P,diagonal([e(r*b)]*5)))
  A=cell(r,.2,.4);B=cell(-r,.2,.4)
  delta=A[1][1]-A[4][4]
  measure('contrast',delta-4*sin(.4)*sin(r*b))
  measure('neg_contrast',delta+B[1][1]-B[4][4])
  operator.append([r,P[0][0].real,P[0][0].imag,delta])
  for name,path,sew in loops:
   pos,a=solve(r,path,sew);neg,c=solve(-r,path,sew)
   measure('reverse_spectrum',max(abs(x-y)for x,y in zip(a,c)))
   for j,((z,w,m),(u,v,n))in enumerate(zip(pos,neg)):
    measure('reverse_holonomy',z-u.conjugate())
    sign.append(abs(z-u));visibility.append(min(m,n))
    examples.append([r,name,j,phase(z),phase(u),phase(w),abs(z-u),abs(z-w),min(m,n)])
 sites,errors['real_space']=finite()
 assert all(v<1e-9 for k,v in errors.items()if k!='bare_difference')
 assert errors['bare_difference']>.01 and max(sign)>.01 and min(visibility)>.5
 print('finite graph real scalars',sites)
 print('max errors except intentional bare_difference',dict(errors))
 print('minimum link overlap',min(visibility),'sign separation range',min(sign),max(sign))
 print('r Re Im contrast',operator)
 for row in examples:
  if row[2]==0:print(*row)
 with open('results.json','w')as f:json.dump(dict(errors=errors,finite_count=sites,controls=operator,rows=examples),f,indent=1)
if __name__=='__main__':run()
