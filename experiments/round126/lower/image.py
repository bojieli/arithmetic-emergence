from config import *
from math import sqrt,exp,pi
from functools import lru_cache
from statistics import fmean
import runpy
beta=runpy.run_path('../../round111/scale/cases.py')['curvature'](False)
c=sqrt(.04*(25+K))
@lru_cache(None)
def radial(r2,tick,n):
 r=sqrt(r2);t=.2*tick
 if r-c*t>220:return 0.
 acc=0.
 for i in range(n):
  tau=(i+.5)*t/n
  q=c*(t-tau)
  w=24*sqrt(1+(beta*tau/24**2)**2)
  acc+=(exp(-((r-q)/w)**2)-exp(-((r+q)/w)**2))/w
 return acc*c*t/(n*r*sqrt(pi))
def estimate(side,shell,n):
 L=side//5
 offsets=range(-shell,shell+1)
 def potential(t,d):
  return sum(radial(L*L*(x*x+y*y)+(d+z*L)**2,t,n) for x in offsets for y in offsets for z in offsets)
 track=[1800*(potential(t,59)-potential(t,61)) for t in range(560,600)]
 return dict(mean=fmean(track),start=track[0],end=track[-1])
results={}
for side in (1000,1200,1280):
 out={}
 for label,shell,n in [('infinite',0,1024),('first',1,512),('second',2,512),('fine',2,1024)]:
  out[label]=estimate(side,shell,n)
 results[side]=out
 print(side,out)
Path('images.json').write_text(json.dumps(results,indent=1))
