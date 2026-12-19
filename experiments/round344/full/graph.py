import sys
sys.path.insert(0,'../../round316/stencil')
import stencil as s, eig,core
from math import sin,cos,pi,tau,sqrt,prod,hypot
from cmath import exp
from fractions import Fraction as Q
from itertools import product
from array import array
nodes=range(-3,4)
weights=[prod((Q(1,5)-j)/(i-j) for j in nodes if j!=i)for i in nodes]
for m in range(7):assert sum(x*i**m for i,x in zip(nodes,weights))==Q(1,5)**m
A=[float(x)for x in weights]
B=1+core.K
coefs=[1,-s.bt,2*s.bt**2-s.ct,-.00004]
def law(y):return sum(x*y**i for i,x in enumerate(coefs,1))
def slope(y):return sum(i*x*y**(i-1)for i,x in enumerate(coefs,1))
def filt(x):return sum(a*exp(5j*i*x)for i,a in zip(nodes,A))
def corrected(x):return exp(1j*x)*filt(x).conjugate()
def common(p):
 t=[4*sin(2.5*x)**2 for x in p]
 return B*sum(z+z*z/12+z**3/90 for z in t)
R=range(5)
N=625
sites=list(product(R,repeat=4))
def idx(x,y,w,z):return (((x%5*5+y%5)*5+w%5)*5+z%5)
def graph(n,p):
 k=core.K/n**2
 # unit primitive on each state i, phase omitted
 def hop(i,d,a):
  x,y,w,z=sites[i]
  return (idx(x+a,y,w,z),idx(x,y+a,w,z+a*x),idx(x,y,w+a,z))[d]
 # add literal signed shift sequences for T,T²,T³ and U f(V)*
 def poly(i,d,rep):
  r={i:1.}
  for _ in range(rep):
   b={}
   for z,v in r.items():
    for a,l in [(0,2.),(-5,-1.),(5,-1.)]:
     t=hop(z,d,a)
     b[t]=b.get(t,0.)+v*l*exp(1j*a*p[d])
   r=b
  return r
 out=[]
 for i in range(N):
  row={i:6*k}
  for d in range(3):
   for l,w in enumerate([1,1/12,1/90],1):
    for j,v in poly(i,d,l).items():row[j]=row.get(j,0.)+w*B*v
   for t,w in zip(nodes,A):
    for sign in [-1,1]:
     a=sign*(1-5*t)
     j=hop(i,d,a);row[j]=row.get(j,0.)-w*k*exp(1j*a*p[d])
  out.append(row)
 return out
def polynomial(Y):
 out=[]
 for i,row in enumerate(Y):
  r={i:1};acc={}
  for a in coefs:
   b={}
   for j,v in r.items():
    for z,w in Y[j].items():b[z]=b.get(z,0.)+v*w
   r=b
   for j,v in r.items():acc[j]=acc.get(j,0.)+a*v
  out.append(acc)
 return out
def spectrum(Y):
 M=array('d',[0])*(2*N*N)
 asym=0.
 for i,row in enumerate(Y):
  for j,v in row.items():
   asym=max(asym,abs(v-Y[j][i].conjugate()))
   eig.put(M,N,i,j,v)
 return eig.solve(M,N)[0],asym
def xy(r,x,y):
 M=array('d',[0])*50
 for j in R:
  eig.put(M,5,j,j,4-2*(y*exp(1j*tau*r*j/5)).real)
  eig.put(M,5,j,(j+1)%5,-x);eig.put(M,5,j,(j-1)%5,-x.conjugate())
 return eig.solve(M,5,True)
def branches(n,p):
 x,y,z=map(corrected,p);k=core.K/n**2
 J=common(p)
 for r,j in product(R,R):
  u=y*exp(1j*tau*j/5)
  if r:levels,vecs=xy(r,x,u)
  else:
   levels=[4-2*((x*exp(1j*tau*a/5)).real+u.real)for a in R]
   vecs=[[exp(1j*tau*a*l/5)/sqrt(5)for l in R]for a in R]
  for w,b in product(R,R):
   v=z*exp(1j*tau*w/5)
   yield J+k*(levels[b]+2-2*v.real),(r,j,w,b),vecs[b]
points=[(0.,0.,0.),(pi/5,0.,-pi/5),(pi,pi,pi),(.101,-.273,.392)]
if __name__=='__main__':
 print('n point minY maxY minL maxL hermY hermL errorY errorL')
 for n,p in product([1,4,16,64],points):
  Y=graph(n,p);l=polynomial(Y)
  a,b=spectrum(Y);v,w=spectrum(l)
  t=sorted(j for j,_,_ in branches(n,p));u=sorted(map(law,t))
  e=max(abs(x-y)for x,y in zip(a,t));h=max(abs(x-y)for x,y in zip(u,v))
  print(n,points.index(p),*['%.10g'%x for x in [a[0],a[-1],v[0],v[-1],b,w,e,h]],flush=True)
  assert len(t)==625 and max(e,h,b,w)<1e-10
