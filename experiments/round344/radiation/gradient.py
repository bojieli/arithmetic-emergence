from beat import *
# Matrix divided differences of F in the eigenbasis of the finite cell
def correction(c,r,p,temporal=False):
 n=c.n;H=c.H;f,b=r
 states=c.spec(f,p[1:]);_,m,v=states[b]
 phases=c.phase(p[1:])
 def coord(x):return sum(a*exp(1j*x*(.2-i)) for a,i in zip(g.A,g.nodes))
 def deriv(x):return sum(1j*(.2-i)*a*exp(1j*x*(.2-i))for a,i in zip(g.A,g.nodes))/(C*n)
 def lambda0(m):return g.common(mul(phases,.2))+m/D/n**2
 def zeta(y):
  x=g.law(y);return law.z(x)
 def slope(y):
  x=g.law(y);a,t,w=[z-x/25 for z in (law.m-2,2,law.m)]
  return -g.slope(y)*(law.f(x)-x*(a*t+t*w+w*a)/1250)
 def ratio(x,y):return (zeta(x)-zeta(y))/(x-y) if abs(x-y)>1e-7 else slope((x+y)/2)
 Z=c.z(r,p);rec=1+(1-Z*Z)+(1-Z*Z)**2
 out=[mul(v,-sin(H*p[0])/H*rec)]
 for j,x in enumerate(phases):
  if temporal:
   out.append(mul(v,c.d(p)[j+1]));continue
  t=4*sin(.5*x)**2
  main=2*g.B*sin(x)*(1+t/6+t*t/30)/(n*C)
  dx=deriv(x)
  if j==0:dv=[-dx*v[(i+1)%5]-dx.conjugate()*v[(i-1)%5]for i in range(5)]
  else:dv=[-2*(dx*exp(1j*tau*f*i/5 if j==1 else 0j)).real*v[i]for i in range(5)]
  U=plus(mul(v,main),dv,K/n**2)
  G=mul(v,0.)
  for a,ma,u in states:
   val=-rec*ratio(lambda0(m),lambda0(ma))/H**2
   G=plus(G,u,val*dotc(U,u))
  out.append(G)
 return out
def check(n,p,K0,r=(1,0)):
 c=Study(n,'filtered')
 x=c.shell(r,p);y=c.shell(r,plus(p,K0,-1))
 S=plus(x,y,-1);d=c.d(S)
 v=c.spec(r[0],p)[r[1]][2];w=c.spec(r[0],y[1:])[r[1]][2]
 z=dotc(v,w)*lor(d,d)/4
 def err(temporal):
  a=correction(c,r,x,temporal);b=correction(c,r,y,temporal)
  T=mtx(lambda i,j:.5*(dotc(a[i],b[j])+dotc(a[j],b[i]))+eta[i][j]*z)
  return length(div(d,T))/(length(d)*size(T))
 return err(False),err(True)
if __name__=='__main__':
 rng=random.Random(34451)
 axis=lambda:norm(tuple(rng.gauss(0,1)for _ in range(3)))
 for i in range(32):
  a,b=axis(),axis()
  for m,alpha in enumerate((0,.5,1,1)):
   for n in (4,8,16,32,64):
    p=mul(a,.8*(n/(1 if m==3 else 4))**alpha)
    print(i,m,n,*check(n,p,mul(b,.19)))
