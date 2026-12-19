from config import *
import json
from math import exp,pi
def J0(a,ref):
 l,_,r,i,u=mode(1,False,ref)
 f,p=1.,complex(r,i)
 z=0.
 for t in range(4):
  z+=e[t]*abs(f)**2
  f,p=(2+.04*(fp(t)-l))*f-p,f
 return .001*l*a*a*sum(x*x for x in u)/5*pi**1.5*12**3*ref**2*z/(2*sum(x*x for x in e))
def predict(upper,blend,ref,count=200):
 l,_,real,imag,_=mode(2,upper,ref)
 k=K/ref**2
 c2=.04*(25*(1+K-k)+k)
 vacuum=(-2 if upper else 2)*(c2/ref**2)
 lb=(9.6*k-.6*mode(2,False,ref)[0]) if blend and upper else l
 bond=(2*.04*k/ref**2*(2.4 if upper else 4.)) if blend else vacuum
 u=[0.]*(40*ref+1)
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
  for t in range((40*ref+1)):
   env=-25*now+vacuum*slope
   u[t]+=mass*p*p*(now.conjugate()*(bond*e[t%4]*env-vacuum*pert)).imag/3
   g=2+.04*(fp(t)-lam)
   pert,plast=g*pert-plast+.04*e[t%4]*(bond*now+2*mu*env),pert
   slope,slast=g*slope-slast-.04*now,slope
   now,prev=g*now-prev,now
 v=[q/norm*ref for q in u]
 return dict(velocity=v[-1],position=.2/ref*(sum(v)-.5*(v[0]+v[-1])),point_ratio=v[-1]/(c2*8),track=v,mu0=lb)

if __name__=='__main__':
 results={}
 prev=json.loads(Path('../../round126/lower/forecast.json').read_text())
 for ref in (1,2):
  print('J0',ref,J0(.05,ref))
  for high in (False,True):
   for blend in (False,True):
    key=('blend' if blend else 'full')+('upper' if high else 'lower')
    r=predict(high,blend,ref)
    assert abs(r['velocity']/predict(high,blend,ref,100)['velocity']-1)<1e-10
    if ref==1:assert abs(prev[key]['velocity']/r['velocity']-1)<1e-12
    results[key+str(ref)]=r
    print(key,ref,r['velocity'],r['point_ratio'],r['mu0'])
 Path('forecast.json').write_text(json.dumps(results,indent=1))
