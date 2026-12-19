from graph import *
def dpoly(x):return sum(1j*(1-5*i)*a*exp(1j*(1-5*i)*x)for i,a in zip(nodes,A))
def d0(x):
 t=4*sin(2.5*x)**2
 return 10*B*sin(5*x)*(1+t/6+t*t/30)
def ratio(y):
 l=law(y)
 if y<1e-14:return 0.
 t=l/25;m=s.m
 return .04*(m-2*t)*(m-2-m*t+t*t)/sin(core.shape(l)[1])*slope(y)/(4*s.lattice.c)
def speed(n,p,only0=False):
 k=core.K/n**2
 x,y,z=map(corrected,p);dx,dy,dz=map(dpoly,p)
 a,b,c=map(d0,p);j=common(p)
 for r in [0]if only0 else range(3):
  if r==0:
   v=j+k*(6-2*(x+y+z).real)
   yield r,0,v,tuple(t-2*k*u.real for t,u in zip((a,b,c),(dx,dy,dz)))
  else:
   vals,vecs=xy(r,x,y)
   for i,h in enumerate(vecs):
    dX=sum(h[l].conjugate()*h[(l+1)%5] for l in R)
    dY=sum(abs(h[l])**2*exp(1j*tau*r*l/5) for l in R)
    yield r,i,j+k*(vals[i]+2-2*z.real),(a-2*k*(dx*dX).real,b-2*k*(dy*dY).real,c-2*k*dz.real)
def theta(n,p,r,i):
 val=common(p);x,y,z=map(corrected,p);k=core.K/n**2
 u=xy(r,x,y)[0][i] if r else 4-2*(x+y).real
 return core.shape(law(val+k*(u+2-2*z.real)))[1]
if __name__=='__main__':
 import random
 rng=random.Random(344)
 print('n charge max_positive max_reversed n_trial max_fd_error best_momentum band')
 for n in [1,4,16,64]:
  maxima=[0.]*3;rev=[0.]*3;pts=[None]*3;err=0.;counts=[0]*3
  for j in range(4000):
   if j<1500:p=tuple(((j%500)+1)*pi/2500*(i<=j//500)for i in range(3))
   else:p=tuple(rng.uniform(-pi,pi)for i in range(3))
   for r,i,y,d in speed(n,p):
    counts[r]+=1
    q=ratio(y)
    v=q*hypot(*d)
    if v>maxima[r]:maxima[r]=v;pts[r]=(p,i)
    rev[r]=max(rev[r],-v)
    if j%203==9:
     z=j%3;t=1e-6
     def val(u):return theta(n,[a+u*(m==z)for m,a in enumerate(p)],r,i)
     err=max(err,abs((val(t)-val(-t))/(8*t*s.lattice.c)-q*d[z]))
  for r in range(3):
   print(n,r,maxima[r],rev[r],counts[r],err,*pts[r])
  assert err<1e-6
