from scatter import *
from math import exp as realexp
def beat(n,p,K,r=(1,0)):
 c=Study(n,'filtered')
 x=c.shell(r,p);y=c.shell(r,plus(p,K,-1))
 S=plus(x,y,-1);d=c.d(S)
 T=c.pair(r[0],r[1],x,r[1],y)
 norm0=c.H**2/(sin(c.H*x[0])*sin(c.H*y[0]))
 fade=realexp(-2*S[0]**2)
 V=scale(T,norm0*fade*c.tensor(S))
 ab=length(div(d,V))/length(d)
 return abs(S[0]),fade,size(V),ab,ab/size(V),ab/n**2
if __name__=='__main__':
 rng=random.Random(34451)
 axis=lambda:norm(tuple(rng.gauss(0,1)for _ in range(3)))
 for i in range(32):
  a,b=axis(),axis()
  for m,alpha in enumerate((0,.5,1,1)):
   for n in (4,8,16,32,64):
    p=mul(a,.8*(n/(1 if m==3 else 4))**alpha)
    print(i,m,n,*beat(n,p,mul(b,.19)))
