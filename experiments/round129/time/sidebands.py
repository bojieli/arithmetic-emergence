from symbol import *
import cmath,json
from pathlib import Path
def coeff(d,p,k,law):
 l,_,j,_=wave(d,p,law)
 m,_,w,_=wave(d,k,law)
 return gamma*(1-l/C)*(1-m/C)*(1-(l+m)/C)*2*(j+w)
def simulate(d,p,k,law):
 w,v,_,wp=dispersion(d,'light',p,0,1,law)
 J=coeff(d,p,k,law)
 lam=wave(d,p,law)[0];l2=lam+wave(d,k,law)[0]
 E=cmath.exp(-.8j*w/d)
 g=(g0,g1,g1,g0)
 # Wronskian transfer on [position/g, temporal flux].
 def cycle(x,y):
  for n in range(4):
   y-=.04*lam*g[n]**2*x
   x+=y/(g[n]*g[(n+1)%4])
  return x,y
 a,_=cycle(1.,0.);b,_=cycle(0.,1.)
 init=(E-a)/b
 x,y=1.,init;u=t=0j
 for n in range(1000*d):
  i=n%4;z=g[i]
  y-=.04*lam*z*z*x;t+=.04*z*z*(J*z*x-l2*u)
  den=z*g[(i+1)%4]
  x+=y/den;u+=t/den
 proj=(t-init.conjugate()*u)/(init-init.conjugate())/x
 return dict(d=d,p=p,k=k,law=law,expected=-wp,measured=proj.imag/200,error=abs(proj.imag/200/wp+1),drift=abs(x-cmath.exp(-200j*w)),transverse=proj.real/200)
def verify(d,law):
 # Mixed derivative of the actual nonlinear neutral force on a 40x40 periodic grid.
 N=40;K,H=W(d);ep=1/d
 def grid(a,b):return [(i//N+a)%N*N+(i%N+b)%N for i in range(N*N)]
 def links(terms):
  return [(w,grid(x,y))for j,w in terms for x,y in [(j,0),(-j,0),(0,j),(0,-j)]]
 near=links([(1,K),(5,H)])
 E=near if law=='full'else links([(1,.8*K),(4,.2*K)])
 def T(f):return [v-sum(c*(v-f[ix[i]])for c,ix in near)/C for i,v in enumerate(f)]
 alpha=2*pi/N
 lateral=[sin(alpha*(i//N))for i in range(N*N)]
 wave0=[cos(3*alpha*(i%N))for i in range(N*N)]
 def accel(u):
  s=T(u);r=[hypot(ep,v)for v in s];B=[v/z for v,z in zip(s,r)]
  out=[]
  for i,v in enumerate(s):
   m=0;flux=0
   for c,ix in E:
    j=ix[i];dv=v-s[j]
    m+=.5*c*dv*dv;flux+=c*(B[i]+B[j])*dv
   out.append(gamma*(flux+m*ep**2/r[i]**3)-v**5)
  return T(out)
 expected=coeff(d,3*alpha*d/.2,alpha*d/.2,law)
 errors=[]
 for amp in [1e-3,1e-4,1e-5]:
  a=[ep*amp*(u+v)for u,v in zip(lateral,wave0)]
  b=[ep*amp*(u-v)for u,v in zip(lateral,wave0)]
  F=[accel(y)for y in [a,b,[-x for x in a],[-x for x in b]]]
  errors.append(max(abs((p-q+r-t)/(4*ep*amp**2)-expected*u*v)for (p,q,r,t),u,v in zip(zip(*F),lateral,wave0))/expected)
 return dict(d=d,law=law,expected=expected,errors=errors)
if __name__=='__main__':
 rows=[simulate(d,p,k,l)for d in [1,8,32,128]for p in [.1,.3,.6,1.] for k in [0.,.0005,.002,.01]for l in ['blend','full']]
 checks=[verify(d,l)for d in [1,8,32]for l in ['blend','full']]
 print(checks)
 for k in [0,.0005,.002,.01]:
  print(k,max(j['error']for j in rows if j['k']==k))
 print(max(j['drift']for j in rows))
 Path('sidebands.json').write_text(json.dumps(dict(checks=checks,rows=rows),indent=1))
