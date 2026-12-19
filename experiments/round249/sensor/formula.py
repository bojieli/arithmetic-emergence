from math import *
from functools import cache
r=1+.04*(.2*log(84.79318771573914)-.8)
D=.02/r
H=[.8,2.,3.5,4.6,5.7,6.3]
test=5.15
def geometry(K):
 k=K/64;J=1+K-k;C=12*(1+K)
 dims=[24,12,20]
 def move(p,a,l):
  j=list(p);j[a]=(j[a]+l)%dims[a];return tuple(j)
 O=(0,0,0);support={O:0};vals=[.5,k/C,J/C]
 for a in range(3):
  for l in [-1,1,-5,5]:support[move(O,a,l)]=1 if abs(l)==1 else 2
 table=[]
 for weights in [[.8*k,.2*k,0],[k,0,J]]:
  A=[0.]*6;B=[0.]*6
  for i,l in support.items():
   u=vals[l]
   for ax in range(3):
    for w,rad in zip(weights,[1,4,5]):
     for s in [rad,-rad]:
      j=move(i,ax,s);n=support.get(j)
      v=0 if n==None else vals[n]
      for idx in [l,n]:
       if idx!=None:
        if i==O:A[idx]+=w
        B[idx]+=u*w*(u-v)
      if (i==O)!=(j==O):A[l+3]+=.5*u*w
      B[l+3]+=.5*u*w*(u-v)**2
  table.append((A,B))
 T=sum(vals[i]**6 for i in support.values())
 return vals,table,T
def columns(geo,m,t,levels):
 vals,table,T=geo
 cb,cf=[[a*(m-1)+b for a,b in zip(A,B)]for A,B in table]
 x=[];y=[]
 for h in levels:
  u=h*t/m
  d=D*u*u/t
  a,b,c=vals
  f=1/sqrt(1+(u*a)**2);g=1/sqrt(1+(u*b)**2);j=1/sqrt(1+(u*c)**2)
  z=[a*f,b*g,c*j,f**3,g**3,j**3]
  x.append(d*sum(p*q for p,q in zip(cb,z)))
  y.append(d*sum(p*q for p,q in zip(cf,z)))
 return x,y
def exact(K,m,gamma,lam,eta,t,levels):
 geo=geometry(K);u,v=columns(geo,m,t,levels)
 return [(h*(1-D*6*(1+K))-D/4096*geo[2]*eta*(h**5*t**4/m**5),gamma*((1-lam)*x+lam*y))for h,x,y in zip(levels,u,v)]
