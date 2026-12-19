from run import *
import csv
rows=list(csv.DictReader(open('scores.csv')))
extra=list(csv.DictReader(open('paths.csv')))
assert len(rows)==34 and len(extra)==32
def key(r):return tuple(float(r[k]) for k in ['h','d','A','eta'])
dd={key(r):r for r in rows}
for k,r in dd.items():
 h,d,a,e=k
 assert int(r['passed'])==int(e<=.1)
 assert r['invalid']=='False'
 if d==8 or h==.125:
  x=dd[(.25,4,a,e)]
  print('peak delta',k,max(abs(float(x[c])-float(r[c])) for c in ['first','second','gap']))
for r in extra:
 if int(r['own']):continue
 ref=dd[float(r['h']),4,float(r['A']),float(r['eta'])]
 assert abs(float(ref['gap'])-float(r['pair']))<1e-5
print('work momentum interp',*[max(float(r[k]) for r in rows) for k in ['work','momentum','interp']])
rng=np.random.default_rng(1214)
def potential(x,s):
 z=x*x
 return np.sum((z-np.roll(z,s))**2)/64
for eta in [0,.01,.05,.1,.25,.5,.7]:
 for step in range(50):
  x=rng.normal(size=5);v=rng.normal(size=5);g=rng.uniform(-.455,.455)
  def V(x):return (1-g*(1-eta))*potential(x,1)-g*eta*potential(x,2)
  def force(s):return x*(np.roll(x*x,s)+np.roll(x*x,-s)-2*x*x)/16
  F=(1-g*(1-eta))*force(1)-g*eta*force(2)
  assert abs((V(x+1e-5*v)-V(x-1e-5*v))/2e-5+F@v)<1e-7
  assert V(x)>=0
