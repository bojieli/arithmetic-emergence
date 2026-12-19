from math import *
from pathlib import Path
import cmath,json,hashlib,statistics
params=json.loads(Path('prior.json').read_text())['tune_kappa']
K=params['kappa'];C=12*(1+K)
A,B=params['samples'][1:3]
U=[A,B,-B,-A]
D=25.;h=.2
def f(x):return x*(-1+.2*log(abs(x)))
def fp(x):return -.8+.2*log(abs(x))
def lam(q):return 4*K*sin(q/2)**2+4*sin(2.5*q)**2
def matrix(l,u):
 v,w=u
 for c in U:v,w=(2+.04*(fp(c)-l))*v-w,v
 return v,w
def angle(l):
 m,n=matrix(l,[1.,0]);p,q=matrix(l,[0,1.])
 assert abs(m*q-n*p-1)<1e-11
 return acos(max(-1,min(1,(m+q)/2)))
def previous(l):
 m,n=matrix(l,[1.,0]);p,q=matrix(l,[0,1.])
 return (cmath.exp(1j*angle(l))-m)/p
def solve(x,y,b,d):
 a=-D+x;g=-D+y;det=a*g-D*D
 return (g*b-D*d)/det,(a*d-D*b)/det
def prepare(N):
 L=[lam(tau*j/N) for j in range(N//2+1)]
 F=[[cos(tau*j*i/N) for i in range(N)] for j in range(N//2+1)]
 def background(phi):
  # g0,g1,c0,c1: ordinary values and checkerboard corrections to the vacuum.
  J=L[1]*phi; y=[[0.]*4 for _ in range(N)]
  for it in range(20):
   residual=[]
   for i,(g,z,u,v) in enumerate(y):
    rhs=[]
    for a,b,c in [(g,u,A),(z,v,B)]:
     p,q=f(c+b+a),f(c+b-a)
     rhs+=[(p-q)/2-fp(c)*a+J*F[1][i],(p+q)/2-f(c)-fp(c)*b]
    residual.append(rhs)
   s=[[0.]*4 for _ in range(N)]
   for j,(l,basis) in enumerate(zip(L,F)):
    # half-box closure separates the ordinary and checkerboard sectors.
    r=0 if j%2 else 1
    b=sum(t*q[r] for t,q in zip(basis,residual))
    d=sum(t*q[r+2] for t,q in zip(basis,residual))
    if r==0:a0,a1=solve(l-fp(A),l-fp(B),b,d)
    else:a0,a1=solve(C-l-fp(A),C-l-fp(B)-2*D,b,d)
    scale=(1 if j in (0,N//2) else 2)/N
    for t,q in zip(basis,s):
     q[r*2]+=a0*t*scale;q[r*2+1]+=a1*t*scale
   err=max(abs(a-b) for v,w in zip(s,y) for a,b in zip(v,w))
   y=s
   if err<2.e-11:break
  assert err<2e-11
  field=[]
  for g,z,u,v in y:
   G=[g,z,z,g]*2
   T=[A+u,B+v,-B-v,-A-u]
   field.append(list(zip(G,T+[-t for t in T])))
  def point(i,t,sign):
   a,b=field[i%N][t%8]
   return a+sign*b
  worst=0
  for i in range(N):
   for t in range(8):
    for m in [-1,1]:
     a=point(i,t,m)
     lap=sum(b*(point(i+j,t,-m)-a+2*(point(i,t,-m)-a)) for j,b in [(-1,K),(1,K),(-5,1),(5,1)])
     worst=max(worst,abs(D*(point(i,t+1,m)-2*a+point(i,t-1,m))-lap-f(a)-J*F[1][i]))
  assert worst<2.e-9
  info=dict(N=N,phi=phi,j=J,lambda1=L[1],actual=sum(x for x,_ in field[0])/8,residual=worst,steps=it+1)
  return info,field
 return background
if __name__=='__main__':
 for n in [40,80,160,320]:
  print(prepare(n)(.1)[0])
