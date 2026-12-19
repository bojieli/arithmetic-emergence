from config import *
from math import exp,pi
def J0(a):
 l,_,r,i,u=design(1,False)
 f,p=1.,complex(r,i)
 z=0.
 for t in range(4):
  z+=e[t]*abs(f)**2
  f,p=(2+.04*(fp(t)-l))*f-p,f
 return .001*l*a*a*sum(x*x for x in u)/5*pi**1.5*24**3*z/(2*sum(x*x for x in e))
def predict(upper,blend,count=200):
 l,_,real,imag,_=design(2,upper)
 vacuum=(-2 if upper else 2)*.04*(25+K)
 lb=(9.6*K-.6*design(2,False)[0]) if blend and upper else l
 bond=(2*.04*K*(2.4 if upper else 4.)) if blend else vacuum
 u=[0.]*41
 norm=0.
 for j in range(count):
  p=(j+.5)*7/(count*5)
  mass=p*p*exp(-(5*p)**2)
  norm+=mass*imag/.2
  lam=l+.5*vacuum*p*p
  mu=lb+.5*bond*p*p
  now,prev=1.,complex(real,imag)
  slope,slast=0j,0j
  pert,plast=0j,0j
  for t in range(41):
   env=-25*now+vacuum*slope
   u[t]+=mass*p*p*(now.conjugate()*(bond*e[t%4]*env-vacuum*pert)).imag/3
   g=2+.04*(fp(t)-lam)
   pert,plast=g*pert-plast+.04*e[t%4]*(bond*now+2*mu*env),pert
   slope,slast=g*slope-slast-.04*now,slope
   now,prev=g*now-prev,now
 v=[q/norm for q in u]
 return dict(velocity=v[-1],position=.2*(sum(v)-.5*(v[0]+v[-1])),point_ratio=v[-1]/(.04*(25+K)*8),track=v,mu0=lb)
if __name__=='__main__':
 results={}
 print('J0',J0(amp0))
 for high in (False,True):
  for blend in (False,True):
   key=('blend' if blend else 'full')+('upper' if high else 'lower')
   r=predict(high,blend)
   assert abs(r['velocity']/predict(high,blend,100)['velocity']-1)<1e-10
   if not blend:
    prev=json.loads(Path('../../round124/noether/discrete.json').read_text())[('upper' if high else 'lower')+'5']
    assert abs(prev['velocity']/r['velocity']-1)<1e-12
   results[key]=r
   print(key,r['velocity'],r['point_ratio'],r['mu0'])
 Path('forecast.json').write_text(json.dumps(results,indent=1))
