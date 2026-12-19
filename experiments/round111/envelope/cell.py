from math import sin,cos,pi,sqrt,acos,log
from cmath import exp
from pathlib import Path
import json
h=.2
K=.20890894205034952
C=12*(1+K)
A=84.79318771573914;B=35.209983648649875
U=(A,B,-B,-A)
def fp(u):return .2*log(abs(u))-.8
r=1+h*h*fp(A)
g=[2*t/(1+r) for t in (1,r,r,1)]
G=sum(v*v for v in g)/4
u=C-25-fp(A);v=C-75-fp(B)
j=.1*g[0]**2/A;l=.1*g[1]**2/B
c0=(v*j-25*l)/(u*v-625);c1=(u*l-25*j)/(u*v-625)
c=[c0,c1,-c1,-c0]
b=sum(t**4/(30*z*z)-.2*t*t*w/z for t,z,w in zip(g,U,c))/4
def mm(a,b):return [[sum(x*y for x,y in zip(r,p)) for p in zip(*b)] for r in a]
def tr(a):return sum(v[i] for i,v in enumerate(a))
def T(l):
 M=[[1,0],[0,1]]
 for u in U:M=mm([[2+h*h*(fp(u)-l),-1],[1,0]],M)
 return M
def shift(l,phi,gamma):
 M=[[int(i==j) for i in range(4)] for j in range(4)]
 for u,t,y in zip(U,g,c):
  mu=phi*t;a=u+y*phi*phi
  left=fp(mu+a);right=fp(mu-a)
  d=(left+right)/2;m=.5*(left-right)*h*h
  x=2+h*h*(d-l*(1-2*gamma*mu))
  z=2+h*h*(d-(C-l)*(1-2*gamma*mu))
  M=mm([[x,-1,m,0],[1,0,0,0],[m,0,z,-1],[0,0,1,0]],M)
 V=M[:2]+[[-x for x in r] for r in M[2:]]
 disc=2*tr(mm(V,V))-tr(V)**2+8
 return acos((tr(V)-sqrt(disc))/4)/(4*h)
def roots(r):
 a=15-10*cos(2*pi*r/5)
 def f(x):return x**5-10*x**3+a*x-4
 z=[]
 for i in range(-350,350):
  x=i/100;y=x+.01
  if f(x)*f(y)<=0:
   for _ in range(55):
    m=(x+y)/2
    if f(m)*f(x)>0:x=m
    else:y=m
   z.append((x+y)/2)
 assert len(z)==5
 return z
def charged(d,r):
 scale=3/d
 xr=roots(r)[-1]
 der=5*xr**4-30*xr**2+15-10*cos(2*pi*r/5)
 l=scale*K*(4-xr)
 M=T(l)
 theta=acos(tr(M)/2)
 fprev=(exp(-1j*theta)-M[0][0])/M[0][1]
 I=fprev.imag/h
 p=1;z=fprev
 n=[]
 for u in U:
  n.append(abs(p)**2)
  z,p=p,(2+h*h*(fp(u)-l))*p-z
 dn=sum(n)/4
 dg=sum(x*y for x,y in zip(g,n))/4
 q=.001*l*dg/I
 dw=dn/(2*I)
 Kx=dw*scale*(1+K/der)
 Kw=dw*scale*(1+.04*K)
 shifts=[]
 for gamma in [0,.001]:
  w0=shift(l,0,gamma)
  for a in [.04,.02,.01]:
   u=shift(l,a,gamma);v=shift(l,-a,gamma)
   shifts.append(dict(gamma=gamma,Phi=a,q=(v-u)/(2*a),beta=(u+v-2*w0)/(2*a*a)))
 harmonics=[]
 for k in (2,3):
  rootsk=roots((k*r)%5)
  for x in rootsk:
   z=scale*K*(4-x)
   err=tr(T(C-z if k==2 else z))-2*cos(k*theta)*(-1 if k==2 else 1)
   harmonics.append(dict(k=k,z=z,error=err))
 # O(1) ordinary branch source is intentional. Check the nonzero harmonics.
 high=[dict(k=k,z=(l0:=4*scale*K*sin(pi*k/5)**2),checker=tr(T(C-l0))+2,direct=tr(T(l0))-2) for k in range(3)]
 return dict(d=d,r=r,lam=l,omega=theta/(4*h),I=I,dw=dw,norm=dn,weighted=dg,Kx=Kx,Kw=Kw if d>2 else None,
  a=G*scale*(1+.04*K),q=q,beta=shifts[-2]['beta'],shift=shifts,harmonics=harmonics,neutral=high)
if __name__=='__main__':
 print('b',b,'G',G,'c',c)
 out=[]
 for d in (2,3):
  for r in (1,2):
   z=charged(d,r)
   print(d,r,z['q'],z['Kx'],z['Kw'],z['shift'][-2],z['shift'][1],min(abs(v['error']) for v in z['harmonics']),z['neutral'])
   out.append(z)
 Path('cell.json').write_text(json.dumps(dict(G=G,b=b,c=c,g=g,rows=out),indent=1,allow_nan=False)+'\n')
