"""Finite-dimensional symbols of four candidate strain laws, no extra packages."""
from math import sin,cos,sqrt,pi,hypot,prod
from itertools import product,combinations,combinations_with_replacement
import json
from pathlib import Path
def pairs(n):return list(combinations_with_replacement(range(n),2))
def axes(n):return [[int(i==j) for i in range(n)] for j in range(n)]
def mat(v,n):
 M=[[0]*n for _ in range(n)]
 for (i,j),x in zip(pairs(n),v):M[i][j]=M[j][i]=x
 return M
def vec(M):return [M[i][j] for i,j in pairs(len(M))]
def basis(n):return [mat(row,n) for row in axes(n*(n+1)//2)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(a):return sqrt(sum(x*x for row in a for x in row))
def mv(M,a):return [dot(r,a) for r in M]
def mm(A,B):return [[dot(x,y) for y in zip(*B)] for x in A]
def tr(A):return [list(x) for x in zip(*A)]
def outer(a,b):return [[x*y for y in b] for x in a]
def lin(a,X,b,Y):return [[a*x+b*y for x,y in zip(s,t)] for s,t in zip(X,Y)]
def diag(d):return [[x if i==j else 0 for i in range(len(d))] for j,x in enumerate(d)]
def congruent(A,X):return mm(mm(A,X),tr(A))
def inner(a,b):return sum(dot(x,y) for x,y in zip(a,b))
def rank(rows,scale=1.0):
 a=[list(t) for t in rows]
 if not a:return 0
 i=0
 for j in range(len(a[0])):
  if i==len(a):break
  k=max(range(i,len(a)),key=lambda x:abs(a[x][j]))
  if abs(a[k][j])<1e-9*scale:continue
  a[k],a[i]=a[i],a[k]
  v=a[i][j]
  a[i]=[x/v for x in a[i]]
  for t in range(i+1,len(a)):
   u=a[t][j];a[t]=[x-u*y for x,y in zip(a[t],a[i])]
  i+=1
 return i
def gauge(p):
 return [lin(1,outer(p,v),1,outer(v,p)) for v in axes(len(p))]
def curvature(p,M):
 return [p[i]*p[k]*M[j][l]+p[j]*p[l]*M[i][k]-p[j]*p[k]*M[i][l]-p[i]*p[l]*M[j][k]
  for (i,j),(k,l) in product(combinations(range(len(p)),2),repeat=2)]
def E(p,g,A):
 # Covariant A, contravariant diagonal g and contravariant output.
 M=diag(g)
 raised=congruent(M,A)
 t=inner(M,A)
 d=mv(raised,p)
 v=mv(M,p)
 s=dot(p,v)
 return lin(1,lin(s,raised,1,lin(-1,outer(d,v),-1,outer(v,d))),1,
            lin(t,outer(v,v),dot(p,d)-s*t,M))
def space(k,f,X,tt=True):
 v=mv(diag(f),k)
 sigma=dot(k,v)
 P=lin(sigma,diag(f),-1,outer(v,v))
 return lin(1,congruent(P,X),(-.5 if tt else 0)*inner(P,X),P)
def cross(k):
 x,y,z=k
 return [[0,-z,y],[z,0,-x],[-y,x,0]]
def dual(k,f,X):
 cof=diag([f[1]*f[2],f[0]*f[2],f[0]*f[1]])
 return congruent(mm(cof,cross(k)),X)
def frame(k):
 n=[v/hypot(*k) for v in k]
 a=mv(cross(n),min(axes(3),key=lambda u:abs(dot(u,n))))
 a=[v/hypot(*a) for v in a]
 b=mv(cross(n),a)
 return n,a,b
def embed(X):return [[0]*4]+[[0]+r for r in X]
def symbols(j,e):
 k=[2*sin(pi*x/20) for x in j]
 k0=.20890894205034987
 K=k0*e*e;H=1+k0-K
 f=[K+H*(1+2*cos(pi*x/10)+2*cos(pi*x/5))**2 for x in j]
 return k,[x if x>1.e-20 else 0 for x in f]
def bands(j,e):
 k,f=symbols(j,e)
 # Rescale for rank tests only where g is nonsingular. Raw and transformed
 # TT actions are compared independently below.
 v=[x*sqrt(y) for x,y in zip(k,f)]
 q=hypot(*v)
 n,a,b=frame(v)
 tt1=lin(1,outer(a,a),-1,outer(b,b));tt2=lin(1,outer(a,b),1,outer(b,a))
 scalars=[lin(1,outer(a,a),1,outer(b,b)),outer(n,n)]
 vectors=[lin(1,outer(n,u),1,outer(u,n)) for u in [a,b]]
 D=diag([sqrt(x) for x in f])
 inv=diag([1/sqrt(x) for x in f])
 g=[-1,*f]; flat=[-1,1,1,1]
 u=[-1,*n]
 off=[-.7,*n]
 row=dict(j=j,e=e,sigma=q*q)
 row['gauge4']=rank([vec(x) for x in gauge(u)])
 row['gauge3']=rank([vec(x) for x in gauge(n)])
 row['R4']=rank([curvature(u,x) for x in basis(4)])
 row['R3']=rank([curvature(n,x) for x in basis(3)])
 row['einstein']=[rank([vec(E(t,flat,x)) for x in basis(4)]) for t in [off,u]]
 row['spatial']=[rank([vec(space(n,[1]*3,x,tt)) for x in basis(3)]) for tt in (False,True)]
 row['pure']=max(max(map(abs,curvature(u,A))) for A in gauge(u))
 row['frequency_constraints']=rank([E(off,flat,x)[0] for x in basis(4)])
 # Initial positions and velocities are independent. Take coefficients of powers 0 and 1 of p0.
 row['constraints']=rank([E([a,*n],flat,embed(x))[0] for x in basis(3) for a in [0,1]])
 assert row['frequency_constraints']==3
 row['kinetic']=rank([vec(E([1,0,0,0],flat,x)) for x in basis(4)])
 row['auxiliary']=max(norm(E([1,0,0,0],flat,x)) for x in basis(4)[:4])
 assert [row[k] for k in ['gauge4','gauge3','R4','R3','constraints','kinetic']]==[4,3,6,3,4,6]
 assert row['einstein']==[6,4] and row['spatial']==[3,2] and row['auxiliary']==0
 row['TT_pole_rank']=rank([*[vec(A) for A in gauge(u)],vec(embed(tt1)),vec(embed(tt2))])-4
 assert row['TT_pole_rank']==2
 row['gauge_residual']=max(norm(E([-q,*k],g,h)) for h in gauge([-q,*k]))
 row['Bianchi']=max(hypot(*mv(E([-.7*q,*k],g,h),[-.7*q,*k])) for h in basis(4))
 row['transverse_leak']=max(norm(space(n,[1]*3,h,True)) for h in vectors+scalars)
 row['trace_extra']=norm(space(n,[1]*3,scalars[0],False))
 # Kinetic coefficient of one normalized tensor component at the pole.
 row['direct_ratio']=q**-4
 row['derivative_error']=row['tensor_error']=row['mapping_error']=0.
 cofactor=[f[1]*f[2],f[0]*f[2],f[0]*f[1]]
 row['trace_control']=inner(scalars[0],congruent(D,dual(k,f,diag(cofactor))))/(prod(f)**2*q*q)
 for h in (tt1,tt2):
  raw=congruent(inv,h)
  # Compare the coefficient at off-shell s=(1-.7^2) sigma, including
  # the perturbation of each constraint.
  E4=E([-.7*q,*k],g,embed(raw))
  canonical=congruent(diag([1]+[1/sqrt(x) for x in f]),E4)
  row['tensor_error']=max(row['tensor_error'],norm(lin(1/(.51*q*q),canonical,-1,embed(h))))
  po=congruent(inv,space(k,f,raw,True))
  d=congruent(D,dual(k,f,raw))
  row['mapping_error']=max(row['mapping_error'],norm(lin(1/(q*q*prod(f)),d,1,h)))
  ratio=inner(d,d)/(inner(po,h)*prod(f)**2)
  row['derivative_error']=max(row['derivative_error'],abs(ratio-1))
  assert abs(inner(po,h)/(q**4*inner(h,h))-1)<1e-10
 # Nonrelativistic source T00=1, p0=0. Invert the trace reversal.
 static=diag([.5,.5,.5,.5])
 ee=E([0,*n],flat,static)
 row['static_error']=norm(lin(1,ee,-1,diag([1,0,0,0])))
 # Rank of the centered chord map. The six mixed entries are freely variable.
 # In dual-face coordinates E+, E- contribute opposite shears. Primitive edges are centered by averaging their endpoints.
 half=[sqrt(1-.04*q*q/4)]+[cos(pi*z/20) for z in j]
 primitive=[vec(diag([u*v for u,v in zip(half,z)])) for z in axes(4)]
 mixed=[axis for pair,axis in zip(pairs(4),axes(10)) if pair[0]!=pair[1]]
 row['centered_rank']=rank(primitive+mixed)
 assert row['centered_rank']==10-sum(x==10 for x in j)
 return row
def singular(j):
 k,f=symbols(j,0)
 sigma=dot(k,mv(diag(f),k))
 out=dict(j=j,f=f,sigma=sigma)
 for key,t in [('pole',-sqrt(sigma)),('temporal',-.71)]:
  p=[t,*k]
  out[key]=dict(gauge=rank([vec(A) for A in gauge(p)]),
   tensor=rank([vec(E(p,[-1,*f],A)) for A in basis(4)]),
   curvature=rank([curvature(p,A) for A in basis(4)]))
 return out
modes=[(1,0,0),(0,0,4),(0,0,10),(1,2,3),(4,1,7),(4,4,4),(3,8,10),(10,10,10),(2,6,9),(4,8,0),(6,7,9)]
if __name__=='__main__':
 cases=[bands(j,e) for j,e in product(modes,[1,.25,.03125])]
 for key in ['gauge_residual','Bianchi','pure','derivative_error','tensor_error','mapping_error','static_error','transverse_leak','trace_extra','trace_control','direct_ratio']:
  print(key,min(r[key] for r in cases),max(r[key] for r in cases))
 singulars=[singular(j) for j in [(0,0,0),(4,0,0),(4,1,0),(4,4,4),(10,10,10)]]
 print(singulars)
 Path('ranks.json').write_text(json.dumps(dict(cases=cases,zero_weight=singulars),indent=1)+'\n')
