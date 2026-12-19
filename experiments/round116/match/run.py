import original_bounds as ref
from math import *
import json
from pathlib import Path
C=float(ref.C)
K=float(ref.K)
L=float(ref.band(1)[0])
H=C-L
f,g,G=map(float,(ref.f,ref.g,ref.G))
def R(l):
 a,b=2+(f-l)/25,2+(g-l)/25
 c=1+((a*b)**2-(a+b)**2)/2
 N=G*(a*b*b-a-b)+(2-G)*(a*a*b-a-b)
 return 2*l*N/(25*acos(c)*sqrt(1-c*c))
def polynomial(d):
 t=[pi*(j+.5)/(d+1) for j in range(d+1)]
 y=[1/sqrt(R((L+H+(H-L)*cos(x))/2)) for x in t]
 return [sum(a*cos(i*b) for a,b in zip(y,t))*(2 if i else 1)/(d+1) for i in range(d+1)]
def evalpoly(c,l):
 x=(2*l-H-L)/(H-L)
 a=b=0.
 for v in c[:0:-1]:a,b=2*x*a-b+v,a
 return c[0]+x*a-b
def optimize(fun,a,b):
 for _ in range(85):
  x=(a*2+b)/3;y=(a+b*2)/3
  if fun(x)<fun(y):a=x
  else:b=y
 return (a+b)/2
def extrema(a,p=0):
 def resp(l):return R(l)*(1-p-a*l/C)
 ts=[L+(H-L)*i/400 for i in range(401)]
 y=[resp(x) for x in ts]
 for i in range(1,400):
  for s in [-1,1]:
   if s*y[i-1]<s*y[i]>s*y[i+1]:ts.append(optimize(lambda t:s*resp(t),ts[i-1],ts[i+1]))
 return min((resp(x),x) for x in ts),max((resp(x),x) for x in ts)
def run():
 lo,hi=0.,.2
 for _ in range(50):
  a=(lo+hi)*.5
  u,v=extrema(a)
  if u[0]+v[0]>2:lo=a
  else:hi=a
 def score(a):
  u,v=extrema(a)
  return -(v[0]-u[0])/(v[0]+u[0])
 free=optimize(score,0,.2)
 out={}
 for name,a in [('original',0),('step',.04*C/12),('balanced',a),('free',free)]:
  u,v=extrema(a)
  scale=2/(u[0]+v[0]) if name=='free' else 1.
  out[name]=dict(a=a,low=u,high=v,scale=scale,error=max(abs(x[0]*scale-1) for x in [u,v]))
  print(name,out[name],flush=True)
 for d in [1,2,4,8,16,32]:
  c=polynomial(d)
  e=0;emin=1e9;emax=-1e9
  for i in range(100001):
   l=L+(H-L)*i/100000
   err=R(l)*evalpoly(c,l)**2-1
   if abs(err)>e:e=abs(err);peak=l
   emin=min(emin,err);emax=max(emax,err)
  out[str(d)]=dict(coeff=c,error=e,minimum=emin,maximum=emax,peak=peak,zero=evalpoly(c,0),edge=evalpoly(c,C))
  print(d,e,peak,evalpoly(c,0),evalpoly(c,C),flush=True)
 Path('results.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':run()
