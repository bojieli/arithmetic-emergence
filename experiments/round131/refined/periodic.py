import json
from config import *
from math import sqrt,exp,pi
from functools import lru_cache
from statistics import fmean
def forecast(ref):
 k=K/ref**2
 c=sqrt(.04*(k+25*(1+K-k)))
 l,_,r,i,_=mode(1,False,ref)
 a=1.;b=complex(r,i)
 vals=[]
 for t in range(4):
  vals.append(abs(a)**2)
  a,b=(2+.04*(fp(t)-l))*a-b,a
 beta=.2*c*c*fmean(vals)/(ref*i)
 @lru_cache(None)
 def radial(r2,tick,s,panels):
  r=sqrt(r2);t=.2*tick/ref
  if r-c*t>100:return 0.
  acc=0.
  for j in range(panels):
   tau=(j+.5)*t/panels
   q=c*(t-tau)
   w=sqrt(12**2+(beta*tau/12)**2+s*s)
   acc+=(exp(-((r-q)/w)**2)-exp(-((r+q)/w)**2))/w
  return acc*c*t/(panels*r*sqrt(pi))
 def estimate(L,s,n):
  offsets=[0] if not L else [-1,0,1]
  def potential(t,d):
   return sum(radial(L*L*(x*x+y*y)+(d+z*L)**2,t,s,n) for x in offsets for y in offsets for z in offsets)
  track=[450*ref*(potential(t,30-1/ref)-potential(t,30+1/ref)) for t in range(280*ref,320*ref)]
  return dict(mean=fmean(track),start=track[0],end=track[-1])
 out=dict(speed=c,beta=beta)
 for L in (0,120,128):
  out[L]=dict(point=estimate(L,0,512),weighted=estimate(L,5,512),check=estimate(L,5,256))
 print(ref,out,flush=True)
 return out
data={ref:forecast(ref) for ref in (1,2)}
Path('periodic.json').write_text(json.dumps(data,indent=1))
