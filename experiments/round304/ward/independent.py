"""Independent matter action Hessian, gravitational permutation checks, and controls."""
from experiment import *
from itertools import permutations
from random import Random
def determinant(a):
 return sum((-1)**sum(p[i]>p[j]for i in I for j in range(i+1,4))*prod(a[i][p[i]]for i in I)for p in permutations(I))
def inverse(g):
 a=[list(g[i])+[int(i==j)for j in I]for i in I]
 for i in I:
  a[i]=[u/a[i][i]for u in a[i]]
  for j in I:
   if i!=j:a[j]=[x-a[j][i]*y for x,y in zip(a[j],a[i])]
 return tuple(tuple(x[4:])for x in a)
def matteraction(p,q,m,g):
 return -sqrt(-determinant(g))*(dot(p,div(q,inverse(g)))+m)
def verify():
 rng=Random(304);random=lambda:rng.uniform(-.6,.6)
 def H():
  h=mtx(lambda i,j:random())
  return mtx(lambda i,j:(h[i][j]+h[j][i])/2)
 vec=lambda:tuple(random()for _ in I)
 he=ge=sy=0
 for i in range(20):
  p,q,k=vec(),vec(),vec()
  h,b,w=H(),H(),H()
  m=abs(random())
  def fd(t):
   return sum(x*y*matteraction(p,q,m,add(add(eta,h,t*x),b,t*y))for x,y in product((-1,1),repeat=2))/(4*t*t)
  centered=(4*fd(.0008)-fd(.0016))/3
  he=max(he,abs(centered-contract(b,scalarcontact(p,q,m,h))))
  l=plus(p,q);o=plus(k,l)
  A=gravity(k,h,l,b,o);B=gravity(k,h,mul(o,-1),w,mul(l,-1))
  ge=max(ge,normdiff(A,einstein_cross(k,h,l,b)))
  sy=max(sy,abs(contract(A,w)-contract(B,b)))
 print('mixed_action_matter_fd grav_direct grav_permuted')
 print(he,ge,sy)
 assert he<1e-8 and max(ge,sy)<1e-11
if __name__=='__main__':verify()
