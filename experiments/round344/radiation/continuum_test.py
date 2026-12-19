from contact import *
from statistics import median
def reference(i,j,ds):
 p,k,q,u,R,er=Study(0,'project').geom(i,j,ds)
 S=plus(p,q,-1);T=plus(k,u,-1)
 def scalar(i,a):
  r,b=i
  return (D*K*base(r)[0][b],sum(abs(v)**2*exp(-1j*tau*a*l/5)for l,v in enumerate(base(r)[1][b])))
 def recoil(m,x,y,X,h):
  a=plus(x,X);b=plus(y,X,-1)
  A=scale(vertex(a,y,m),contract(h,vertex(x,a,m))/(lor(a,a)+m))
  B=scale(vertex(x,b,m),contract(h,vertex(b,y,m))/(lor(b,b)+m))
  return add(add(A,B),scalarcontact(x,y,m,h))
 total=scale(eta,0);mx=0
 for a in range(5):
  m,c=scalar(i,a);l,v=scalar(j,-a)
  w=D*K*(2-2*cos(tau*a/5))
  H=field(vertex(p,q,m),lor(S,S)+w)
  B=field(vertex(k,u,l),lor(T,T)+w)
  A=recoil(m,p,q,T,B);F=recoil(l,k,u,S,H)
  G=add(E.einstein_cross(S,H,T,B),masscontact(H,B),-w)
  term=add(add(A,F),G)
  mx=max(mx,length(div(R,term))/(length(R)*(size(A)+size(F)+size(G))))
  total=add(total,term,c*v)
 return project(R,total),mx
def parity(i,j,ds):
 rev=lambda t:(5-t[0],t[1])
 cases=[Coupled(4,'unfiltered').run(i,j,ds),Coupled(4,'unfiltered').run(rev(i),rev(j),tuple(mul(x,-1)for x in ds))]
 y,z=[c[1]for c in cases]
 return length(plus(y,(z[0].conjugate(),-z[1].conjugate()),-1))/length(y)
if __name__=='__main__':
 rows=[t.split()for t in open('contact.txt')]
 assert len(rows)==480
 tests=[]
 for ix,(i,j,ds)in enumerate(samples()):
  v,err=reference(i,j,ds)
  a=parity(i,j,ds)
  for line in rows:
   if int(line[0])!=ix or int(line[2])!=1:continue
   y=tuple(map(complex,line[-2:]))
   tests.append((ix,int(line[1]),err,a,length(plus(v,y,-1))/length(v),float(line[6]),float(line[9])))
 with open('detail.txt','w') as f:
  for t in tests:print(*t,file=f)
 print('max continuum residual, parity',max(t[2]for t in tests),max(t[3]for t in tests))
 for n in (4,8,16,32):
  g=[t for t in tests if t[1]==n]
  m=[median(t[z]for t in g)for z in (4,5,6)]
  print(n,*m,max(t[4]for t in g),max(t[5]for t in g))
  if n==32:print('rate',prior[0]/m[0],prior[1]/m[1])
  prior=m
 for i in (0,1,2,-1,3):
  print('coefficient',i,median(float(r[6])for r in rows if int(r[2])==i and int(r[1])==32))
