from math import *
from functools import lru_cache
from itertools import accumulate
from collections import defaultdict
import sys
sys.path.insert(0,'../../round344/dimension')
from study import w,K,B,m,b,a,eta as cyc
def pulse(M,J):
 v=[1]
 for j in range(J):
  o=[0]*M
  v=list(accumulate(x-y for x,y in zip(v+o,o+v)))[:-1]
 assert sum(v)==M**J
 return [x/M**J for x in v]
def slope(M,J):
 v=pulse(M,J)
 return sum((x-y)**2 for x,y in zip(v+[0],[0]+v))
@lru_cache(None)
def radial(d,J,step=.0005):
 # midpoint rule, compare double step
 I=W=0.
 for i in range(round(32/step)):
  u=(i+.5)*step
  s=(sin(u/2)/(u/2))**(2*J)
  I+=u**(d-1)*s
  W+=u**(d-2)*s*sin((J+2)*u)
 return I*step,W/I
def speed(alpha):
 return sqrt(alpha*B*m*(m-2)*2)
def prediction(d,J,C,alpha):
 omega=2*pi**(d/2)/gamma(d/2)
 i,wake=radial(d,J)
 return omega*i/(2*pi*speed(alpha))**d/C, wake
def direct():
 # independent real-space stroboscopic drive and readout. collapse counter-uniform sector
 N=20
 def shift(i,k,dx):
  x,y=i%N,i//N
  return (x+dx)%N+y*N if k==0 else x+N*((y+dx)%N)
 row=defaultdict(float)
 for k in (0,1):
  for step,coeff in [(1,1),(2,1/12),(3,1/90)]:
   for j in range(-step,step+1):
    row[shift(0,k,5*j)]+=B*coeff*comb(2*step,step+j)*(-1)**j
  for j,wj in zip(range(-3,4),w):
   row[0]+=2*K*float(wj)
   for s in (-1,1):
    row[shift(0,k,s*(1-5*j))]-=K*float(wj)
 indices=range(N*N)
 rows=[[(shift(shift(i,0,t%N),1,t//N),1.5*r) for t,r in row.items()] for i in indices]
 def apply(x):
  return [sum(r*x[t] for t,r in row) for row in rows]
 def lam(x):
  out=[-.00004*v for v in x]
  for c in [a,-b,1,0]:
   out=[c*v+u for v,u in zip(x,apply(out))]
  return out
 def transfer(x):
  coeff=[1,-.02*2*m*(m-2),.02*(m*m+2*m-4)/25,-.04*m/625,.02/15625]
  out=[coeff[-1]*v for v in x]
  for c in reversed(coeff[:-1]):
   out=[c*v+u for v,u in zip(x,lam(out))]
  return out
 M,J=3,4
 v=pulse(M,J)
 dt=(J+2)*M
 prev=cur=[0.]*(N*N)
 work=late=0.
 for t,f in enumerate(v+[0.]*dt):
  nxt=[2*x-y for x,y in zip(transfer(cur),prev)]
  nxt[0]+=f
  work+=f*(nxt[0]-prev[0])/2
  if t>=dt:late+=v[t-dt]*cur[0]
  prev,cur=cur,nxt
 check=[2*work,late/(2*M*work)]
 g0=(1+cyc)*(1+1/cyc)**2-(1+cyc)-(1+1/cyc)
 G=[1+cyc,1+1/cyc,1+1/cyc,1+cyc]
 prev=cur=[0.]*(N*N)
 work=late=0.
 before=0.
 for t,f in enumerate(v+[0.]*dt):
  now=cur[0]
  if t>=dt:late+=v[t-dt]*now
  for j in range(4):
   nxt=[G[j]*x-y-.04*z for x,y,z in zip(cur,prev,lam(cur))]
   if not j:nxt[0]+=f
   prev,cur=cur,nxt
  work+=f*(cur[0]-before)/2
  before=now
 return check+[2*work/g0,late/(2*M*work)]
rows={}; rawchecks={}
for line in open('data.txt'):
 D,n,M,J,N,C,alpha,mass,wake,dip,err,raw,rlate,freeE=map(float,line.split())
 D,n,M,J,N,C=map(int,(D,n,M,J,N,C))
 if M==3:
  q,r,o,p=direct()
  print('real-space work*2 and wake residuals',q-mass,r-wake,o-raw,p-rlate)
  assert abs(q-mass)<1e-12 and abs(r-wake)<1e-10 and abs(o-raw)<1e-12 and abs(p-rlate)<1e-10
  continue
 d=D-(C>1)
 eta=mass/(2*slope(M,J))
 rows[D,n,M,J,N//M,C,alpha]=(eta,wake,mass,dip/(2*slope(M,J)),err/mass)
 if N==M*160:
  if n==1 and J==12 and C==1 and alpha==3/D:
   rawchecks[D,M]=(raw/(2*slope(M,J)),rlate,freeE/(2*slope(M,J)))
  pred,late=prediction(d,J,C,alpha)
  print(D,n,M,J,C,alpha,'eta,wake,dipEta,relWorkError,absWakeError,bound/mass',*('%.10g'%x for x in (eta,wake,dip/(2*slope(M,J)),mass*M**d/pred-1,abs(wake-late),err/mass)))
  if M>=128:
   assert abs(mass*M**d/pred-1)<.0003 and abs(wake-late)<.0001
assert len(rows)==66
for key,rec in rawchecks.items():print('direct tick source D M eta wake freeEta',*key,*rec)
print('c_3 and impedance',speed(1),1/(4*pi*speed(1)**3))
print('max relative omitted',max(x[-1] for x in rows.values()))
for D in range(2,6):
 def get(M,N=160):return rows[D,1,M,12,N,1,3/D]
 pred,wake=prediction(D,12,1,3/D)
 p,q=radial(D,12,.001)
 a0,b0=radial(D,12)
 print('D,predicted scaled 2W,wake,quadrature halving differences',D,pred,wake,p-a0,q-b0)
 print('D,exponents work eta and dipEta',D,*(log2(get(256)[i]/get(128)[i]) for i in (2,0,3)))
 print('D,wake per box factor 40,60,160,200',D,*(get(128,N)[1] for N in [40,60,160,200]))
 print('D,160:200 relative work difference',D,get(128)[0]/get(128,200)[0]-1)
