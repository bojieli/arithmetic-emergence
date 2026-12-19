"""Supplemental equal-group-speed limit using Decimal and analytic traces."""
from decimal import Decimal as D, localcontext
from pathlib import Path
import json
dt=D('0.2'); F=D(25)
def force(x):return x*(-1+dt*x.ln())
def fp(x):return D('-.8')+dt*x.ln()
def solve(M,v):
 m=[a+[b] for a,b in zip(M,v)]
 for i in range(len(m)):
  j=max(range(i,len(m)),key=lambda k:abs(m[k][i]))
  m[i],m[j]=m[j],m[i]
  m[i]=[v/m[i][i] for v in m[i]]
  for j in range(len(m)):
   if j!=i:m[j]=[a-m[j][i]*b for a,b in zip(m[j],m[i])]
 return [v[-1] for v in m]
def tune():
 A,B,C=map(D,['84.793','35.21','14.507'])
 for _ in range(8):
  a=fp(A);b=fp(B)
  f=[F*(B-A)+C*A-force(A),F*(A-3*B)+C*B-force(B),(a+F)*(b+F)-F*F]
  M=[[C-F-a,F,A],[F,C-3*F-b,B],[dt*(F+b)/A,dt*(F+a)/B,D(0)]]
  x,y,z=solve(M,f);A-=x;B-=y;C-=z
 return A,B,C
def trig(x):
 s=v=x;c=u=D(1)
 for j in range(1,130):
  u*=-x*x/(2*j*(2*j-1));v*=-x*x/(2*j*(2*j+1))
  s+=v;c+=u
  if s==s+v and c==c+u:break
 return s,c
def cell(r,k):
 e=(D(5).sqrt()-1)/2;g=-1-e
 if r==2:e,g=g,e
 a=4+e;b=4+g
 z=D(7)
 for _ in range(12):
  f=(z-6)*((z-a)*(z-b-1)-1)-2*(z-b-1)
  df=((z-a)*(z-b-1)-1)+(z-6)*(2*z-a-b-1)-2
  z-=f/df
 derivative=df*((z-a)*(z-b+1)-1)
 return k*(8-z),2+2*k/derivative
def rays(r,branch,target):
 A,B,C=tune()
 k=C/12-1
 base,curvature=cell(r,k)
 def kin(q):
  s,c=trig(q);u,w=trig(5*q)
  l=base+2*k*(1-c)+2*(1-w)
  a=2+(fp(A)-l)/F;b=2+(fp(B)-l)/F
  y=a*a*b*b-(a+b)**2+2
  sin=(1-y*y/4).sqrt()
  omega_prime=2*(a+b)*(a*b-2)/(8*dt*F*sin)
  v=dt*omega_prime*(2*k*s+10*u)
  return v,l,y,sin,omega_prime
 lo,hi=map(D,('0.02','0.18') if branch=='low' else ('0.2','0.45'))
 assert (kin(lo)[0]-target)*(kin(hi)[0]-target)<0
 for _ in range(400):
  q=(lo+hi)/2
  if q==lo or q==hi:break
  if (kin(q)[0]<target)==(branch=='low'):lo=q
  else:hi=q
 v,l,y,sin,omega_prime=kin(q)
 eta=1+fp(A)/F
 ga=2/(1+eta);gb=2-ga
 d,e=solve([[C-F-fp(A),F],[F,C-3*F-fp(B)]],[ga**2/(10*A),gb**2/(10*B)])
 def product(U,V):
  return [[sum(x*y for x,y in zip(a,b)) for b in zip(*V)] for a in U]
 def zero():return [[D(0)]*4 for _ in range(4)]
 U=[zero() for _ in range(3)]
 for i in range(4):U[0][i][i]=D(1)
 for h,g,z in zip([A,B,-B,-A],[ga,gb,gb,ga],[d,e,-e,-d]):
  G=[zero() for _ in range(3)]
  for j,p in [(0,l),(2,C-l)]:
   G[0][j][j]=2+(fp(abs(h))-p)/F
   G[0][j][j+1]=D(-1);G[0][j+1][j]=D(1)
   G[1][j][2-j]=dt*g/h/F
   G[2][j][j]=(dt*z/h-(g/h)**2/10)/F
  T=[zero() for _ in range(3)]
  for n in range(3):
   for a in range(n+1):
    m=product(G[a],U[n-a])
    for i in range(4):
     for j in range(4):T[n][i][j]+=m[i][j]
  U=T
 for m in U:
  for i in (2,3):m[i]=[-a for a in m[i]]
 def trace(m):return sum(m[i][i] for i in range(4))
 t0,t1,t2=map(trace,U);assert t1==0
 r2=t0*t2-trace(product(U[0],U[2]))-trace(product(U[1],U[1]))/2
 y2=(t2*y-r2)/(2*y-t0)
 beta=-y2/(8*dt*sin)
 Dx=curvature*omega_prime
 return dict(kappa=k,q=q,v=v,beta=beta,Dx=Dx,polar=beta*Dx,branch_gap=abs(2*y-t0))
def evaluate(precision):
 with localcontext() as ctx:
  ctx.prec=precision
  rows=[]
  for r in (1,2):
   a,b=(rays(r,branch,D('.68')) for branch in ('low','high'))
   rows.append(dict(harmonic=r,low=a,high=b,ratio=a['polar']/b['polar']))
  return rows
if __name__=='__main__':
 lo=evaluate(42);hi=evaluate(72)
 for a,b in zip(lo,hi):
  print(a['harmonic'],float(a['ratio']))
  for k in ['low','high']:
   x=a[k];y=b[k];print(k,float(x['q']),float(x['v']),float(x['beta']),float(x['Dx']),float(x['polar']))
   for j in x:assert abs(x[j]/y[j]-1)<D('1e-33')
   assert abs(y['v']-D('.68'))<D('1e-65')
 Path('rays.json').write_text(json.dumps(dict(digits42=lo,digits72=hi),default=str,indent=2)+'\n')
