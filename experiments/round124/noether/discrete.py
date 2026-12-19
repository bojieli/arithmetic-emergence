"""Long wavelength spatial approximation with discrete Floquet time retained."""
import json
from config import *
from cases import design,K,fp,e
from math import exp
def predict(high,s,count):
 l,w,real,imag,cell=design(2,high)
 A=(-2 if high else 2)*.04*(25+K)
 vals=[0.]*41
 norm=0
 for j in range(count):
  p=(j+.5)*7/(count*s)
  mass=p*p*exp(-(s*p)**2)
  norm+=mass*imag/.2
  lam=l+.5*A*p*p
  now,prev=1.,complex(real,imag)
  slope,slast=0j,0j
  pert,plast=0j,0j
  for k in range(41):
   env=-s*s*now+A*slope
   vals[k]+=mass*p*p*A*(now.conjugate()*(e[k%4]*env-pert)).imag/3
   g=2+.04*(fp(k)-lam)
   pert,plast=g*pert-plast+.04*e[k%4]*(A*now+2*lam*env),pert
   slope,slast=g*slope-slast-.04*now,slope
   now,prev=g*now-prev,now
 v=[q/norm for q in vals]
 return dict(velocity=v[-1],position=.2*(sum(v)-.5*(v[0]+v[-1])),point_ratio=v[-1]/(.04*(25+K)*8),track=v)
if __name__=='__main__':
 out={}
 for high in (False,True):
  for s in (3,5,7.5,10):
   result=predict(high,s,200)
   alt=predict(high,s,100)
   print(high,s,result['velocity'],result['position'],result['point_ratio'])
   assert abs(alt['velocity']/result['velocity']-1)<1e-10
   out[('upper' if high else 'lower')+str(s)]=result
 Path('discrete.json').write_text(json.dumps(out,indent=1))
