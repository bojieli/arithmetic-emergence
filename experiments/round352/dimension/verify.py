from study import *
from collections import defaultdict
from cmath import exp

def scalar(p):
 t=4*sin(5*p/2)**2
 y=(1+K)*t*(1+t*(1/12+t/90))
 return y+2*K*sum(r*(1-cos((1-5*j)*p)) for j,r in zip(range(-3,4),coeffs))/78125
def exactmoments(d,t):
 # H(Y)^2 has degree 32 in Y and trig degree <=512 per variable.
 # Build exact quadrature moments of Y, and evaluate H(Y) with decimal arithmetic.
 from decimal import Decimal as R,localcontext
 with localcontext() as ctx:
  ctx.prec=50
  def mul(v,w):
   return [sum((v[j]*w[i-j] for j in range(i+1)),R(0)) for i in range(33)]
  def moment(dip):
   out=[R(0)]*33
   for i in range(1024):
    p=2*pi*i/1024
    u=R(scalar(p)*3/d)
    r=R((1-cos(p)) if dip else 1)/1024
    for j in range(33):
     out[j]+=r;r*=u/R(j+1)
   return out
  x=moment(0);v=moment(1) if t else x
  for _ in range(d-1):v=mul(v,x)
  v=[z*factorial(i) for i,z in enumerate(v)]
  h=[R(0),R(.04),-R(.04)*R(b),R(.04)*R(a),-R(.04)*R(.00004)]+[R(0)]*28
  p=[R(m)-2]+[R(0)]*32
  q=[2*R(m)]+[R(0)]*32
  op=mul(mul(h,[s-t for s,t in zip(p,h)]),[s-(R(m)+2)*t+r for s,t,r in zip(q,h,mul(h,h))])
  return [float(sum(s*t for s,t in zip(v,w))) for w in (op,mul(op,op))]
def finite():
 # Independent real-space operator on 20x20, compare with exact torus sums at negative energy.
 N=20
 def shift(i,k,dx):
  x,y=i%N,i//N
  return (x+dx)%N+y*N if k==0 else x+N*((y+dx)%N)
 row=defaultdict(float)
 for k in (0,1):
  for step,c0 in [(1,1),(2,1/12),(3,1/90)]:
   for j in range(-step,step+1):
    row[shift(0,k,5*j)]+=(1+K)*c0*comb(2*step,step+j)*(-1)**j
  for j,wj in zip(range(-3,4),coeffs):
   row[0]+=2*K*wj/78125
   for s in (-1,1):row[shift(0,k,s*(1-5*j))]-=K*wj/78125
 indices=range(N*N)
 rows=[[(shift(shift(i,0,t%N),1,t//N),1.5*r) for t,r in row.items()] for i in indices]
 def Y(x):return [sum(r*x[t] for t,r in row) for row in rows]
 def lam(x):
  out=[-.00004*v for v in x]
  for c in [a,-b,1,0]:out=[c*v+u for v,u in zip(x,Y(out))]
  return out
 def op(x):
  coeff=[0,.04*2*m*(m-2),-.04*(m*m+2*m-4)/25,.08*m/625,-.04/15625]
  out=[coeff[-1]*v for v in x]
  for c in reversed(coeff[:-1]):out=[c*v+u for v,u in zip(x,lam(out))]
  return out
 def dot(v,w):return sum(x*y for x,y in zip(v,w))
 def combi(x,y,t):return [a+t*b for a,b in zip(x,y)]
 delta=[1.]+[0.]*(N*N-1)
 for dip in [0,1]:
  v=delta if not dip else [sqrt(.5),-sqrt(.5)]+[0.]*(N*N-2)
  rho=128;z=-.7
  def fun(x):return combi(combi(op(x),x,-z),v,-z*rho*dot(v,x))
  x=[0.]*len(v);r=p=v
  for _ in range(30):
   q=fun(p);alpha=dot(r,r)/dot(p,q)
   x=combi(x,p,alpha);r1=combi(r,q,-alpha)
   if dot(r1,r1)<1e-25:break
   p=combi(r1,p,dot(r1,r1)/dot(r,r));r=r1
  P=[2*pi*j/N for j in range(N)]
  G=sum((1-dip*cos(p))/(H(1.5*(scalar(p)+scalar(q)))-z) for p in P for q in P)/N**2
  err=abs((1+rho)*(dot(x,v)-G/(1-z*rho*G)))
  print('real-space finite resolvent residual',dip,err)
  assert err<1e-10
 y=op(delta);s=.01;w=combi(y,delta,-s)
 rho=dot(w,w)/(s*w[0]);v=[x/sqrt(dot(w,w)) for x in w]
 residual=combi(w,v,-s*rho*v[0])
 print('finite compact trap residual',sqrt(dot(residual,residual)))
 assert dot(residual,residual)<1e-23
 # Actual local initial datum u0=0,u1=delta; check compact free oscillation.
 prev=[0.]*len(v);cur=delta
 peak=0.
 for j in range(1,41):
  f=op(cur)
  acc=combi(f,v,-rho*dot(f,v)/(1+rho))
  prev,cur=cur,combi(combi([-x for x in prev],cur,2.),acc,-1.)
  peak=max(peak,max(map(abs,cur[1:])),abs(cur[0]-sin((j+1)*angle(s))/sin(angle(s))))
 print('finite trap trajectory max error over 40 cycles',peak)
 assert peak<1e-9
def check():
 data=load()
 change=0.
 for d in range(2,6):
  for t in [0,1]:
   hi=data[d,t,fine];lo=data[d,t,coarse]
   C=coeff(d,t)
   mu,mu2=exactmoments(d,t)
   err=abs(lowmass(d,C)-hi[3])
   print('D dip massErr momentErr1 momentErr2 acousticMassErr acousticMass',d,t,abs(hi[0]-1),hi[1]-mu,hi[2]-mu2,err,lowmass(d,C))
   assert abs(hi[0]-1)<1e-10 and abs(hi[1]-mu)<1e-7 and abs(hi[2]-mu2)<1e-6
   assert err<1e-10
   for rho in [128,512,2048]:
    mode=response(d,t,hi,rho);old=response(d,t,lo,rho,order=7)
    r,q=survival(d,C,hi,rho,mode,4096);r1,q1=survival(d,C,hi,rho,mode,8192)
    change=max(change,abs(r-r1),abs(q-q1),abs(mode[4]/old[4]-1),abs(mode[1]/old[1]-1))
    assert r>.96 and abs(q-exp(-1))<.01
    if not t and d==3:
     print('relative resistance error vs continuum',rho,mode[2]*4*pi*speed(d)**3-1)
 print('max absolute mass/coherence or relative width/frequency change',change)
 assert change<1e-5
finite()
check()
