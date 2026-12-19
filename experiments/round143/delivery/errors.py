from score import *
from functools import lru_cache
@lru_cache(None)
def moments(d,l):
 dx=.2/d
 m=5*d*(1<<l)
 return dx*sum(math.cos(math.pi*j/(2*m))**16 for j in range(-m,m))
def sensor(row,l,d,p):
 v,phase,t,h,_=row[11+l*5:16+l*5]
 # h = min(|A|,|B|)*dx/40, t = intensity times dx.
 mass=moments(d,l)
 raw=d*2**(-p-1)
 a=(math.sqrt(5)-1)/4
 dr=raw*2*(1+4*a)/(1+4*a*a)
 dh=raw*2*mass/40
 dt=2*dr*math.sqrt(t*mass)+dr*dr*mass
 if t+dt<1e-6 or h+dh<=1e-6 or v*t+dt<=(t-dt)*1e-12:return 5
 if t-dt<1e-6 or h-dh<=1e-6 or v*t-dt<=(t+dt)*1e-12:return None
 ang=2*(math.asin(dt/(t*v))+2*math.asin(dh/h))
 frac=phase*5/math.tau
 if abs(frac-round(frac))+ang*5/math.tau>=.5:return None
 return 3*round(frac)%5
def sure(x,d,p):
 a=set(sensor(x,i,d,p) for i in range(3))
 return 5 in a or len(a-{None})>=2 or None not in a
def contamination(x):
 a=[]
 for l in range(3):
  v,phase,t,h,_=x[11+l*5:16+l*5]
  # A real bias of 2e-12 dominates every vector in this disk independently of its angle.
  if h<=1e-6 or t<1e-6:return False
  if v>=.25e-12:return False
 return True
def bounds(data):
 groups={}
 for j,r in data:
  if j[10]!=19.5:continue
  d,q,a,b,s,law,g=j[:7]
  active=g and min(a,b)>=0
  ix,k=first([aperture(w,0)[1]for w in r],3)
  use=r[:ix+1]if active and ix>=0 else r
  lo=20;hi=70
  assert all(sure(x,d,hi)for x in use)
  while hi-lo>1:
   p=(lo+hi)//2
   if all(sure(x,d,p)for x in use):hi=p
   else:lo=p
  tag='active' if active else 'off' if not g else 'absent'
  groups.setdefault(tag,[]).append((hi,first([0 if contamination(x)else 5 for x in r],3)[1]==0))
 for tag,vals in groups.items():
  print(tag,len(vals),min(x[0]for x in vals),max(x[0]for x in vals),sum(x[1]for x in vals))
if __name__=='__main__':
 import sys
 for f in sys.argv[1:]:
  print(f)
  bounds(json.load(open(f+'.json')))
