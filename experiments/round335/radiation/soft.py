from emit import *
def forecast(n,ds):
 a,e,d=ds
 wave=lambda x:shell(n,0,mul(x,.7),1)
 p,k,q,u=[wave(x)for x in (a,mul(a,-1),e,mul(e,-1))]
 S,H,w=source(n,p,q);K,B,v=source(n,k,u)
 # derivative of the emitted lattice frequency per unit momentum at the origin
 c=sqrt(law.metric(n,(0.,)*3)[1][0])/L.c if n else 1.
 r=(-c,*d)
 U=scale(eta,0)
 for x,sign,h in [(p,-1,B),(k,-1,H),(q,1,B),(u,1,H)]:
  def slope(z):return (den(n,plus(x,r,z))-den(n,plus(x,r,-z)))/(2*z)
  D=(4*slope(.0005)-slope(.001))/3
  U=add(U,V(n,x,x),sign/D)
 return project(r,scale(U,contract(B,V(n,p,q))))
def rel(y,z):return length(plus(y,z,-1))/length(z)
if __name__=='__main__':
 for i,ds in enumerate(sample()):
  ref=forecast(0,ds)
  for n in (4,16,0):
   predicted=forecast(n,ds)
   for t in (.04,.01,.0025,.000625):
    err,gap,delta,ward,old,diff,*z=run(n,ds,t)
    y=mul(z[:2],t);o=mul(z[2:],t)
    print(i,n,t,err,gap,delta,ward,old,diff,rel(y,predicted),rel(o,predicted),rel(y,ref),rel(predicted,ref),*predicted,*y)
