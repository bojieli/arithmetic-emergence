"""Locate the instability interval against the analytical local expansion."""
import json
from model import *
half=(-off).sqrt()/abs(sp)
rate0=(-off).sqrt()/(D('1.6')*(1-trace(lstar)**2/4).sqrt())
def case(e,P,ch,gamma):
 def disc(l):return transfer(l,e,P,ch,gamma)[1]
 def growth(l):
  m,d=transfer(l,e,P,ch,gamma)
  if d>=0:return 0.
  return abs(cmath.acos(complex(float(m)/2,math.sqrt(float(-d))/2)).imag)/(.8*float(e))
 pred=lstar+P*shift(ch,gamma)
 rad=half*e*abs(P)
 a=pred
 dt=D('1e-14')
 for _ in range(5):
  left,middle,right=disc(a-dt),disc(a),disc(a+dt)
  a+=dt/2*(left-right)/(left+right-2*middle)
 assert disc(a)<0
 def edge(sign):
  lo,hi=a,a+sign*rad*2
  assert disc(hi)>0
  for _ in range(50):
   mid=(lo+hi)/2
   if disc(mid)>0:hi=mid
   else:lo=mid
  return (lo+hi)/2
 left,right=edge(-1),edge(1)
 width=(right-left)/2
 rate=growth(a)
 data=dict(e=float(e),phi=float(P),sector='charged' if ch else 'neutral',gamma=float(gamma),
           predicted=float(pred),predicted_inside=left<pred<right,offset_radii=float((a-pred)/rad),
           minimum=float(a),disc=float(disc(a)),lower=float(left),upper=float(right),rate=rate,
           rate_error=abs(rate/float(rate0*abs(P))-1),width_error=float(abs(width/rad-1)))
 # Determine a real axial momentum by direct inversion of the lattice dispersion.
 base=float(e*e)*.21591825714206958 if ch else 0.
 if base>=float(left):return data
 K=float(k0*e*e)
 W=1+float(k0)-K
 def spatial(q):return base+4*K*math.sin(q/2)**2+4*W*math.sin(2.5*q)**2
 def q(l):
  lo,hi=0.,.1
  for _ in range(60):
   mid=(lo+hi)/2
   if spatial(mid)<float(l):lo=mid
   else:hi=mid
  return (lo+hi)/2
 x=q(a)
 dq=min(q(right)-x,x-q(left))
 N=10*math.ceil(math.pi/(10*dq))
 index=round(N*x/math.tau)
 l=D(str(spatial(math.tau*index/N)))
 assert left<l<right
 data.update(q=x,p=x/(.2*float(e)),period=N,index=index,witness=float(l),growth=growth(l))
 return data
if __name__=='__main__':
 print('half, rate',half,rate0)
 rows=[case(D(2)**(-j),D(m)*i,ch,gamma) for j in [0,4,5,7,10,12] for m in ['.001','.01','.1','1e-6'] for i in [-1,1] for ch,gamma in [(1,g0),(0,g0),(0,D(0))]]
 for phi in [1e-6,.001,.01,.1]:
  for sect,gam in [('neutral',0),('charged',.001),('neutral',.001)]:
   v=[t for t in rows if abs(t['phi'])==phi and t['sector']==sect and t['gamma']==gam]
   print(phi,sect,gam,sum('witness' in z for z in v),sum(z['predicted_inside'] for z in v),*[max(abs(z[k]) for z in v) for k in ['offset_radii','width_error','rate_error']])
 print(next(t for t in rows if t['gamma'] and t['e']==1/128 and t['phi']==.1 and t['sector']=='neutral'))
 Path('resonance.json').write_text(json.dumps(dict(off=float(off),half=float(half),rate=float(rate0),
          charged_shift=float(shift(1)),neutral_shift=float(shift(0)),rows=rows),indent=1)+'\n')
