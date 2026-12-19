"""Numerical and integrity checks independent of scoring."""
from bands import band
from forecast import *
import check
verify('freeze');verify('band_freeze');verify('protocol')
assert forecasts()==Path('predictions.json').read_bytes()
check.reference()
res=[]
for theta in [0,.002,.04,.08,.12,.19]:
 for ratio in [.995,.998,.999]:
  e,g=band(theta,ratio,.999)
  h=1e-5
  der=(band(theta+h,ratio,.999)[0]-band(theta-h,ratio,.999)[0])/(2*h)
  res.append(abs(g-der))
print('max band derivative error',max(res))
assert max(res)<1e-8
prior=json.loads(Path('predictions.json').read_text())
def independent(w,v,d):
 # direct gradient by central differences of frequency over k
 c=math.sqrt(1.01)
 n=1 if d<2 else 2
 k0=1/math.sqrt(n)
 dt=.2; sigma=.1/(2*c*c)
 width=1/math.sqrt(1-(v/c)**2)
 rt=math.exp(-sigma*(v*width*dt)**2/2)
 def frequency(k):
  correction=0
  for h,g in [(.2,.25),(1,1)]:
   r0=math.exp(-sigma*h*h/2)
   b=math.exp(-sigma*(h*k0*width)**2/2)*math.exp(-sigma*h*h*(1-k0*k0)/2)
   correction+=n*g*(r0-b*math.cos(h*k*k0))
  return math.acos((math.cos(w*dt)-dt**2*correction)/rt)/dt
 a,b=0,1
 for i in range(50):
  k=.5*(a+b)
  u=1.e-5
  if (frequency(k+u)-frequency(k-u))/(2*u)>v:b=k
  else:a=k
 return frequency(k)-k*v
delta=[abs(z['values']['contracted']-independent(z['rest']['rate'],p['v'],p['axis'])) for p in prior for r in p['cases'] for z in r['pred']]
print('max dispersion difference',max(delta))
assert max(delta)<1e-10
if Path('results.json').exists():
 x=json.loads(Path('results.json').read_text())
 assert x['complete'] and len(x['runs'])==12
 for t in x['runs']:
  assert len(t['cases'])==12 and len(t['signs'])==5
  assert all(len(q['diagnostics'])==6 for q in t['signs'])
  assert all(z['pred'][0]['values']['contracted']>0 for z in t['cases'])
 print('all final score counts verified')
