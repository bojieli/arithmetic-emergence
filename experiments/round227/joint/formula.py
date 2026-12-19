import math
K=.20890894205034952
r=1+.04*(.2*math.log(84.79318771573914)-.8)
eps=.125;k=K*eps**2;J=1+K-k;C=12*(1+K);D=.02/r
ell=1-6*D*(k+J)
def shift(i,a,j,L):
 v=list(i);v[a]=(v[a]+j)%(L if a<2 else 12 if L==12 else 10);return tuple(v)
O=(0,0,0)
def geometry(L):
 A={O:.5}
 for a in range(3):
  for s,weight in [(1,k/C),(5,J/C)]:
   for d in (s,-s):
    t=shift(O,a,d,L);A[t]=A.get(t,0)+weight
 return sum(x**6 for x in A.values()),[(u,[(A.get(j,0.),w,(i==O)!=(j==O))for a in range(3)for d,w in [(1,.8*k),(-1,.8*k),(4,.2*k),(-4,.2*k)] for j in [shift(i,a,d,L)]]) for i,u in A.items()]
tables={L:geometry(L)for L in [12,14,18]}
from functools import cache
@cache
def terms(L,m,h):
 T,rows=tables[L];mu=h/m
 def f(u):return u/math.sqrt(1+(mu*u)**2)
 G=0
 for n,(u,pairs)in enumerate(rows):
  t=f(u);b=.5/(1+(mu*u)**2)**1.5
  for v,w,edge in pairs:
   val=t+f(v);dif=u-v
   G+=u*w*(val*dif+b*(dif*dif+(m-1)*edge))
   if n==0:G+=(m-1)*w*val
 return -D*eps**4*T*mu**5,D*mu*mu*G
def first(L,m,h,gamma):
 odd,even=terms(L,m,h)
 return ell*h+odd+gamma*even
def confound():
 h=4;L=12;g=.032
 target=first(L,3,h,g);odd,even=terms(L,6,h)
 gamma=(target-ell*h-odd)/even
 assert .0<=gamma<=.08
 return [(L,3,1,h,g),(L,6,2,h,gamma)]
