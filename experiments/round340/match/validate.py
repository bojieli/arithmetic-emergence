import match as M
from match import *
rng=random.Random(34077)
rows=[list(map(float,x.split()))for x in open('speed.txt')]
def transfer(l):
 a=1+law.eta-l/25;b=1+1/law.eta-l/25
 X,Y,Z,W=1.,0.,0.,1.
 for t in (a,b,b,a):X,Y,Z,W=t*X-Z,t*Y-W,X,Y
 return (X+W)/2
def spatial(n,x):
 k=law.K/n**2;J=1+law.K-k
 a,b=stencil.ab(1/n);l,d,e=stencil.higher(1/n)
 t=[4*sin(2.5*v)**2 for v in x];y=[sin(5*v)**2 for v in x]
 def part(i):
  v=1-t[i]/4
  F=1+a*y[i]-b*(y[i-1]+y[i-2])+l*t[i]*y[i]-d*(y[i-1]**2+y[i-2]**2)+e*y[i-1]*y[i-2]
  return (J+24*k/25*(1-(1-v**4)**3))*t[i]*F
 return 4*k*sum(sin(v/2)**2 for v in x)+sum(map(part,range(3)))
err=0;peak=0;bad=0;worst=0
for n in (32,1,4,16,2,8):
 for fixed in (2,1,0):
  for order in (6,4):
   M.speed=prepare(n,order,fixed)
   if n>=4:
    for i in (1,15,54):
     kind,ds,t=list(examples())[i]
     x=run(n,geometry(n,kind,ds,t),order,'full')
     ref=next(r for r in rows if r[:5]==[order,n,kind,i,fixed])
     worst=max(worst,max(abs(a-b)for a,b in zip(x,ref[5:])))
   if fixed!=2:continue
   a,b=stencil.ab(1/n);l,d,e=stencil.higher(1/n)
   assert 4*a+16*l<.82 and e<=b and 1-2*b-2*d>0
   for j in range(500):
    x=tuple(rng.uniform(-law.pi,law.pi) for _ in range(3)) if j else (law.pi,)*3
    lam=spatial(n,x);peak=max(peak,lam)
    actual=stencil.features(0,0,1/n,x)
    err=max(err,abs(lam-actual[0]),abs(transfer(lam)-cos(actual[1])))
    assert lam<=law.C+1e-12 and abs(transfer(lam))<=1+1e-12
print('transfer and spatial error, peak, reorder error',err,peak,worst)
assert err<2e-12 and worst<1e-12
print('fixed uncapped corner n=4',12*(1+law.K+24*law.K/25/16),transfer(14.6))
assert transfer(14.6)<-1
# Is the new linear conservation law exact at large phase?
for order in (4,6):
 n=4;M.speed=prepare(n,order,2)
 for f in (1,2,4):
  p,k,q,u,R,er=geometry(n,1,list(examples())[13][1],.21)
  p,q=[shell(n,0,mul(v[1:],f),1)for v in (p,q)]
  def deriv(x):
   y=L.ang(n,x)
   return tuple(sin(v)*(1+2*sin(v/2)**2/3+(8*sin(v/2)**4/15 if order==6 else 0))*(n/.8 if not j else M.speed*5*n)for j,v in enumerate(y))
  d=deriv(plus(p,q,-1));P=vertex(deriv(p),deriv(q),0)
  print('linear',order,f,length(div(d,P))/(length(d)*size(P)))
