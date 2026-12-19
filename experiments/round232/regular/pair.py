from decimal import Decimal as D,localcontext
from functools import lru_cache
import itertools
from enumerate_graphs import V,M,n,power
def graph(s):
 A=[[int(i!=j and (bool(set(u)&set(v)) ^ (s and ((u in M)!=(v in M))))) for j,v in enumerate(V)]for i,u in enumerate(V)]
 return {j:power(A,j) for j in (1,4,5)}
models=[graph(False),graph(True)]
def calculate(model,i,j,strength,prec):
 with localcontext() as c:
  c.prec=prec
  one=D(1);h=D(strength);k0=D('.20890894205034952');k=k0/64;J=1+k0-k;C=12*(1+k0)
  g=1+D('.04')*(D('.2')*D('84.79318771573914').ln()-D('.8'))
  root=(0,0,0,i)
  @lru_cache(None)
  def edges(site,d):
   x,y,w,a=site
   row=model[d][a]
   out=[]
   for t in (-d,d):
    out.extend([(((x+t)%20,y,w,a),one),((x,(y+t)%20,w,a),one)])
    out.extend((((x,y,(w+t)%20,b),D(z)/12**d) for b,z in enumerate(row) if z))
   return out
  def field(site):
   x,y,w,a=site
   return h if x==y==w==0 and a in (i,j) else D(0)
  def lap(f,v):
   x=f(v)
   return sum(vv*q*(x-f(w)) for d,vv in ((1,k),(5,J)) for w,q in edges(v,d))
  @lru_cache(None)
  def F(site):return field(site)-lap(field,site)/C
  @lru_cache(None)
  def B(site):
   t=F(site)
   return t/(one+t*t).sqrt()
  def density(site):
   x=F(site)
   a=B(site)
   der=one/(one+x*x).sqrt()**3
   total=D(0)
   for d,p in ((1,D('.8')),(4,D('.2'))):
    for v,q in edges(site,d):
     diff=x-F(v)
     total+=p*k*q*((a+B(v))*diff+der*diff*diff/2)
   return total
  def sixth(site):return F(site)**5
  uncoupled=h+D('.02')/g*(-lap(field,root)-(sixth(root)-lap(sixth,root)/C)/4096)
  coupled=uncoupled+D('.02')*D('.032')/g*(density(root)-lap(density,root)/C)
  return uncoupled,coupled
def paired(i,j,h,precision):
 y=[calculate(m,i,j,h,precision) for m in models]
 return [b-a for a,b in zip(*y)]
if __name__=='__main__':
 for i,j in [(26,21),(26,25),(27,19)]:
  for h in ('.5','4','7'):
   d=paired(i,j,h,50);e=paired(i,j,h,80)
   print(i,j,h,*d,*e,flush=True)
