import sys,random,json
sys.path.insert(0,'../../round250/stress')
from core import *
rng=random.Random(26300)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def trial(r,b,e,s):
 def theta(x):return features(0,0,e,x)[1]
 def m(x,t=1):return mode(r,b,e,x,t)
 for j in range(250):
  sample=lambda:[rng.uniform(-pi,pi) for i in range(3)]
  p=m(sample());a=sample();c=sample()
  def point(t):
   q=m([x+t*(y-x)for x,y in zip(a,c)],s)
   u=[x+y for x,y in zip(p,q)]
   return cos(u[0])-cos(theta(u[1:])),u,q
  lo=0;hi=1;ref=point(lo)[0]
  if ref*point(hi)[0]>=0:continue
  for _ in range(60):
   mid=(lo+hi)/2
   if point(mid)[0]*ref>0:lo=mid
   else:hi=mid
  err,u,q=point(mid)
  T,k,A,J,F=kernel(r,b,e,p,q)
  if r:
   def coeff(r,p,m):
    a=cell(r,*p[1:3])[1][b]
    return sum(v*exp(-1j*tau*m*i/5)for i,v in enumerate(a))/5
   U=[[0j]*4 for _ in range(4)]
   for m in range(-2,3):
    a=list(p);a[1]+=tau*m/5
    z=list(q);z[1]-=tau*m/5
    D=kernel(r,b,e,a,z)[0]
    mult=coeff(r,p,m)*coeff(-r,q,-m)
    for i in range(4):
     for j1 in range(4):U[i][j1]+=mult*D[i][j1]
   T=U
  l,t,_=features(0,0,e,u[1:]);z=shape(l)[0]
  if abs(sin(t))<.1:continue
  g=[1]+[sqrt((1-z)/(8*l)*(K*e*e+(1+K-K*e*e)*(1+2*cos(x)+2*cos(2*x))**2))for x in u[1:]]
  w=[x*y for x,y in zip(k,g)]
  n=[x/hypot(*w[1:]) for x in w[1:]]
  X=[[x/g[i]/g[j]for j,x in enumerate(row)]for i,row in enumerate(T)]
  size=hypot(*(abs(x) for row in X for x in row))
  def check(X):
   d=hypot(*(abs(dot(w,row))for row in X))/(size*hypot(*w))
   sign=[-1,1,1,1]
   R=sum(abs(x)**2*sign[i]*sign[j]for i,row in enumerate(X)for j,x in enumerate(row))-.5*abs(sum(sign[i]*X[i][i]for i in range(4)))**2
   return d,R/size**2
  P=[[float(i==j)-n[i]*n[j] for j in range(3)]for i in range(3)]
  M=[[sum(P[i][a]*P[j][b]*X[a+1][b+1]for a in range(3)for b in range(3))for j in range(3)]for i in range(3)]
  tt=(sum(abs(x)**2 for row in M for x in row)-.5*abs(sum(M[i][i]for i in range(3)))**2)/size**2
  d,R=check(X)
  X[0][0]*=1.001
  bad,_=check(X)
  if tt<1e-6 or bad<1e-9:continue
  assert abs(err)<1e-10 and d<1e-7 and abs(R-tt)<1e-7
  return dict(r=r,b=b,e=e,s=s,p=p,q=q,theta=t,error=err,alias=abs(u[0])>pi,tt=tt,residue=R,div=d,control=bad)
rows=[trial(r,0,e,s) for r in (0,1,2) for e in (1,.25,.0625,.015625)for s in (1,-1)]
print(len(rows),sum(x!=None for x in rows))
for x in rows:
 if x:print(x['r'],x['e'],x['s'],x['alias'],x['tt'])
open('physical.json','w').write(json.dumps(rows,indent=1))
