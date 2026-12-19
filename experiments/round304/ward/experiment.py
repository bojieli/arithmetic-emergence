from cases import *
from lattice import *
from action import gravity
def emitter(n,r,p,q):
 S=plus(p,q,-1)
 P=F(n,r,p,q);d=skew(n,S);w=lor(d,d)
 return S,field(P,w),P,w
def leg(n,r,p,q,k,h,sym):
 a=plus(p,k);b=plus(q,k,-1)
 da=den(n,r,a);db=den(n,r,b)
 A=scale(F(n,r,a,q,sym),contract(h,F(n,r,p,a,sym))/da)
 B=scale(F(n,r,p,b,sym),contract(h,F(n,r,b,q,sym))/db)
 return A,B,min(abs(da),abs(db))
def matter(n,r,p,q,k,h):
 T=scalarcontact(near(n,p),near(n,q),mass(r),avg(n,k,h))
 return scale(T,form(n,r,p,q))
def run(n,r,vs,signs,pol):
 p,q,k,u=vs
 p=shell(n,r,p,signs[0]);q=shell(n,r,q,signs[1])
 S,hS,P,w=emitter(n,r,p,q)
 if pol>=0:
  K=shell(n,0,k,signs[2]);hK=tt(skew(n,K),pol)
  T=scale(eta,0);v=1e9
 else:
  s=(r+1)%3
  k=shell(n,s,k,signs[2]);u=shell(n,s,u,signs[3])
  K,hK,T,v=emitter(n,s,k,u)
 R=plus(S,K);d=skew(n,R)
 contact=matter(n,r,p,q,K,hK)
 if pol<0:contact=add(contact,matter(n,s,k,u,S,hS))
 contact=avg(n,R,contact)
 E=avg(n,R,gravity(near(n,S),avg(n,S,hS),near(n,K),avg(n,K,hK),near(n,R)))
 err=0
 if n==0:
  direct=einstein_cross(S,hS,K,hK)
  err=normdiff(E,direct)/max(1,size(direct))
 source=plus(conng(gamma(S,hS),T),conng(gamma(K,hK),P))
 gap=min(abs(w),abs(v))
 rows=[]
 for sym in ([0,1,2] if n else [False]):
  A,B,a=leg(n,r,p,q,K,hK,sym);gap=min(gap,a)
  recoil=add(A,B)
  if pol<0:
   X,Y,b=leg(n,s,k,u,S,hS,sym)
   recoil=add(recoil,add(X,Y));gap=min(gap,b)
  scale0=length(d)*(size(recoil)+size(contact)+size(E))
  scores=[length(div(d,V))/scale0 for V in (recoil,add(recoil,contact),add(recoil,E),add(add(recoil,contact),E),add(add(recoil,contact),add(E,B,-1)))]
  identity=length(plus(div(d,E),source,-1))/scale0
  if n==0:err=max(err,identity,length(plus(div(d,add(recoil,contact)),source))/scale0)
  rows.append([int(sym),*scores,identity])
 return gap,err,rows
if __name__=='__main__':
 for n in [0,4,16,64,128]:
  for pol in [-1,0]:
   print(n,pol,run(n,1,geometries[0],(1,-1,1,1),pol))
