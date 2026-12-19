import sys
sys.path.insert(0,'../../round268/scatter')
from aliases import *
A=(1,0);B=(2,0)
def center(y,z):return (0,tau*y/5,tau*z/5)
def filters(x):
 c=[(1+2*cos(q)+2*cos(2*q))/5 for q in x]
 return [1,c[0]**2,prod(c),prod(c)**2,prod(((1+2*cos(q))/3)**2 for q in x)]
def event(a,b,beta,n):
 e=1/n;h=.2*e;H=4*h
 centers=[center(0,b),center(0,-b),center(-a,-b),center(a,b)]
 def shell(rb,axis,sign):
  m=sqrt(mass(rb)**2+4*K*f0/8*sin(pi*b/5)**2)
  return boost((hypot(m,.45),*mul(unit(axis),sign*.45)),beta),m
 legs=[shell(rb,axis,sign)for axis in ((1,2,-1),(2,-1,3)) for rb,sign in [(A,1),(B,-1)]]
 P=[x[0]for x in legs]
 k=plus(P[0],P[2],-1)
 target=contract(kg(P[0],P[2],legs[0][1]),kg(P[1],P[3],legs[1][1]))/(-product(k,k))
 x,y,z,w=[mul(p[1:],h/c)for p in P]
 mid=mul(plus(x,y),.5);rel=plus(z,mid,-1)
 x=plus(x,centers[0]);y=plus(y,centers[1])
 def energy(rb,x):return features(*rb,e,x)[1]/H
 total=energy(A,x)+energy(B,y)
 def point(t):
  u=plus(plus(mid,rel,t),centers[2]);v=plus(plus(mid,rel,-t),centers[3])
  return energy(A,u)+energy(B,v)-total,u,v
 lo=.5;hi=1.5
 if point(lo)[0]*point(hi)[0]>0:return dict(a=a,b=b,beta=beta,n=n,failed=True)
 for j in range(50):
  t=(lo+hi)/2
  if point(t)[0]<0:lo=t
  else:hi=t
 E,z,w=point(t)
 sums=[0j]*5;div=match=0;transfers=[]
 for m in range(-2,3):
  U,d,F,_,i=vertex(A,x,z,m,e)
  V,l,G,_,j=vertex(B,y,w,-m,e)
  div=max(div,i,j)
  match=max(match,hypot(*plus(d,l)))
  den=-product(d,d)
  assert den>0
  amp=F*G*contract(U[1],V[1])/(den*target)
  filt=filters(plus(plus(x,z,-1),(tau*m/5,0,0)))
  sums=plus(sums,[amp*f*f for f in filt])
  transfers.append([m,a,2*b,amp.real,amp.imag])
 return dict(a=a,b=b,beta=beta,n=n,E=abs(E),delta=t-1,div=div,match=match,target=target,amp=list(map(abs,sums)),transfers=transfers)
def score(rows):
 for n in (8,32,128,512):
  z=[r for r in rows if r['n']==n and not r.get('failed')]
  print(n,len(z),[max(x[k]for x in z) for k in ['E','div','match']])
  for j in range(5):
   t=[x['amp'][j]for x in z]
   print(j,max(abs(1-y)for x,y in zip(z,t) if x['a']==x['b']==0),max(y for x,y in zip(z,t)if x['a'] or x['b']),max(abs(y-t[i-i%4])for i,y in enumerate(t)))
  print('min overlap at any grid point',min(hypot(*t[-2:]) for x in z for t in x['transfers']))
if __name__=='__main__':
 rows=[event(a,b,v,n)for n in (8,32,128,512)for a in range(-2,3)for b in range(-2,3)for v in ((0,0,0),(.4,0,0),(0,.8,0),mul(unit((2,1,-3)),.8))]
 Path('results.json').write_text(json.dumps(rows,indent=1))
 score(rows)
