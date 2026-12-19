from base import *
from functools import lru_cache
import cmath
@lru_cache(None)
def cell(d,r,p):
 # In a uniform field the two signed link lengths 1,4 combine on the transverse cell.
 K=K0/d**2*(1-2*p)
 out=[0.]*(20*d+1)
 for j in range(5):
  q=[float(i==0) for i in range(5)]
  v=q
  for t in range(20*d+1):
   out[t]+=q[0]/5
   q,v=[2*y-v[i]+.04*(fp(t)*y-K*((4-2*cos(2*pi*(r*i+j)/5))*y-q[i-1]-q[(i+1)%5])) for i,y in enumerate(q)],q
 return out
@lru_cache(None)
def forecast(d,delta=.00001):
 def diff(p):
  return [a-b for a,b in zip(cell(d,1,p),cell(d,2,p))]
 z=diff(0.)
 dp=[(a-b)/(2*delta) for a,b in zip(diff(delta),diff(-delta))]
 return dict(value=z[-1],slope=dp[-1],r1=cell(d,1,0.)[-1],r2=cell(d,2,0.)[-1])
if __name__=='__main__':
 q={}
 for d in (1,2,3,4,6,12,24,48,96):
  v=forecast(d)
  alt=forecast(d,.0001)
  q[d]=dict(**v,derivative_check=alt['slope'])
  print(d,v['value'],v['slope'],alt['slope'])
 Path('forecast.json').write_text(json.dumps(q,indent=1))
