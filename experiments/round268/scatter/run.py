import sys,json
from pathlib import Path
sys.path.insert(0,'../../round250/stress')
from core import *
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def plus(x,y,t=1):return tuple(a+t*b for a,b in zip(x,y))
def mul(x,t):return tuple(t*a for a in x)
def unit(x):return mul(x,1/hypot(*x))
f0=shape(0)[2]**2/2
c=sqrt(f0*25*(1+K)/8)
def mass(rb):
 r,b=rb
 return sqrt(f0*2*K*cell(r,0.,0.)[0][b])/.8 if r else 0.
def boost(p,v):
 g=1/sqrt(1-dot(v,v))
 return (g*(p[0]+dot(v,p[1:])),*plus(p[1:],v,g*(p[0]+g/(1+g)*dot(v,p[1:]))))
s=(1,-1,-1,-1)
def product(p,q):return sum(a*b*t for a,b,t in zip(p,q,s))
def kg(p,q,m):
 return [[(p[i]*q[j]+p[j]*q[i]-int(i==j)*s[i]*(product(p,q)-m*m))/2 for j in range(4)]for i in range(4)]
def contract(A,B):
 def tr(x):return sum(x[i][i]*s[i]for i in range(4))
 return 2*sum(s[i]*s[j]*x*y for i,row in enumerate(A)for j,(x,y) in enumerate(zip(row,B[i])))-tr(A)*tr(B)
def pair(a,b,p,u,v,boostv):
 def shell(m,t):return boost((hypot(m,p),*mul(unit(t),p)),boostv)
 return [shell(mass(rb),mul(axis,sign)) for axis in [u,v] for rb,sign in ((a,1),(b,-1))]
def continuum(a,b,P):
 x,y,z,w=P
 A=kg(x,z,mass(a));B=kg(y,w,mass(b))
 k=plus(x,z,-1)
 return -contract(A,B)/product(k,k),(A[0][0]+B[0][0])/2
def lattice(a,b,P,e):
 h=.2*e;H=4*h
 x,y,z,w=[p[1:] for p in P]
 tot=plus(x,y);mid=mul(tot,.5);rel=plus(z,mid,-1)
 def vec(rb,x):return mode(*rb,e,mul(x,h/c))
 def energy(rb,x):return -vec(rb,x)[0]/H
 E=energy(a,x)+energy(b,y)
 def residual(t):return energy(a,plus(mid,rel,t))+energy(b,plus(mid,rel,-t))-E
 lo=.8;hi=1.2
 if residual(lo)*residual(hi)>=0:return None
 for _ in range(48):
  t=(lo+hi)/2
  if residual(t)*residual(lo)>0:lo=t
  else:hi=t
 z=plus(mid,rel,t);w=plus(mid,rel,-t)
 def vertex(rb,p,q):
  u=vec(rb,p);v=mul(vec(rb,q),-1)
  T,D,*_=kernel(*rb,e,u,v)
  t=plus(u,v)[1:]
  l,_,_=features(0,0,e,t)
  f=shape(l)[2]**2/(1+shape(l)[0])
  g=[1]+[sqrt(f/8*(K*e**2+(1+K-K*e**2)*(1+2*cos(z)+2*cos(2*z))**2))for z in t]
  d=[o*j for o,j in zip(D,g)]
  U=[[o/(g[i]*g[j]) for j,o in enumerate(row)]for i,row in enumerate(T)]
  k2=dot(d[1:],d[1:])
  B=[[((k2 if i==j else 0)-d[i]*d[j])/4 if i*j else 0 for j in range(4)] for i in range(4)]
  def tensor(t):return [plus(r,v,t) for r,v in zip(U,B)]
  def error(A):return hypot(*(dot(row,d)for row in A))/(hypot(*d)*hypot(*(x for row in A for x in row)))
  div=max(error(tensor(j)) for j in range(3))
  # Geometric overlap on the smooth transfer. Single cell has mean squared norm one.
  def cellvec(p):return cell(rb[0],p[1],p[2])[1][rb[1]]
  overlap=abs(sum(v1*v2.conjugate() for v1,v2 in zip(cellvec(u),cellvec(mul(v,-1)))))if rb[0]else 1
  return tensor,d,div,overlap
 U,d,i,o=vertex(a,x,z)
 V,k,j,r=vertex(b,y,w)
 den=-product(d,d)
 assert den>0
 amp=[contract(U(t),V(t))/den for t in range(3)]
 target,shift=continuum(a,b,P)
 return dict(energy=abs(residual(t)),div=max(i,j),matching=hypot(*plus(d,k)),den=den,adjust=t-1,amp=amp,overlap=o*r,
  raw=[v/target-1 for v in amp],physical=[v*o*r/target-1 for v in amp],ident=abs(amp[1]-amp[0]-(U(0)[0][0]+V(0)[0][0])/2)/abs(target))
def main():
 rows=[]
 cases=[((0,0),(0,0)),((1,0),(0,0)),((1,0),(2,0)),((1,4),(2,3))]
 u=(1,2,-1)
 directions=[(2,-1,3),(-1,2,2),(1,-2,3)]
 boosts=[(0,0,0),(.4,0,0),(0,.8,0),mul(unit((2,1,-3)),.8)]
 for a,b in cases:
  for p in (.35,1.2):
   for v in directions:
    static=continuum(a,b,pair(a,b,p,u,v,boosts[0]))[0]
    for beta in boosts:
     P=pair(a,b,p,u,v,beta)
     target,shift=continuum(a,b,P)
     assert abs(target/static-1)<1e-11
     for n in (8,32,128,512):
      data=lattice(a,b,P,1/n)
      rows.append(dict(a=a,b=b,p=p,v=v,beta=beta,target=target,shift=shift,n=n,data=data))
 Path('results.json').write_text(json.dumps(rows,indent=1))
 for n in (8,32,128,512):
  z=[x['data'] for x in rows if x['n']==n and x['data']]
  print(n,len(z),[max(abs(t[k])for t in z)for k in ['energy','div','matching','ident']])
  for k in ['raw','physical']:print(k,[max(abs(t[k][j])for t in z)for j in range(3)])
if __name__=='__main__':main()
