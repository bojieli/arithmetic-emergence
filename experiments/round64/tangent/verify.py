"""Independent checks for the spatial tangent and all 72 scored traces."""
from run import *
def stencil():
 # Independent exact local mode transformation of the twelve-link stencil.
 omega=4*math.pi/5
 worst=0;maximum_linear=0;worst_fd=0
 for x in range(5):
  def coefficient(i):
   return cmath.rect(1/(i+1),.473*i)
  offsets=[0,0,x,-x]+[0]*8
  def base(i):return .4*math.cos(.53*i)+.02*i
  def m(i,r):
   return (coefficient(i)*cmath.exp(1j*omega*r)).real
  def action(e,r):
   z=base(0)+e*m(0,r)
   return sum((.25 if k<6 else 1)*(base(k+1)+e*m(k+1,r+shift)-z) for k,shift in enumerate(offsets))+z*(-1+.1*math.log(z*z))
  expected=(-.8+.1*math.log(base(0)**2))*coefficient(0)+sum((.25 if k<6 else 1)*(coefficient(k+1)*cmath.exp(1j*omega*shift)-coefficient(0)) for k,shift in enumerate(offsets))
  e=1.e-5
  fd=.4*sum((action(e,r)-action(-e,r))/(2*e)*cmath.exp(-1j*omega*r) for r in range(5))
  worst_fd=max(worst_fd,abs(expected-fd))
  for r in range(5):
   analytic=(-.8+.1*math.log(base(0)**2))*m(0,r)+sum((.25 if k<6 else 1)*(m(k+1,r+shift)-m(0,r)) for k,shift in enumerate(offsets))
   maximum_linear=max(maximum_linear,abs((expected*cmath.exp(1j*omega*r)).real-analytic))
   worst=max(worst,abs((action(e,r)-action(-e,r))/(2*e)-analytic))
 assert max(worst,worst_fd)<1.e-8 and maximum_linear<1.e-12
 print('stencil max derivative, projected derivative, exact mode',worst,worst_fd,maximum_linear)
def independent(z):
 return list(accumulate([cmath.phase(b*a.conjugate()) for a,b in zip(z,z[1:])],initial=0.))
def regression(z):
 s=(len(z)-1)/2
 return sum((j-s)*a for j,a in enumerate(z))/(.2*sum((j-s)**2 for j,a in enumerate(z)))
def check():
 for name in ['protocol','analysis','freeze']:verify(name)
 assert forecasts()==Path('predictions.json').read_bytes()
 cases=json.loads(Path('results.json').read_text())
 assert len(cases)==18 and len({(p['s'],p['d'],p['age']) for p in cases})==18
 slope_max=0
 for case in cases:
  name='%s_%s_%s.txt'%(case['s'],case['d'],case['age'])
  z=rows(Path('spatial'+name))[-601:]
  y=rows(Path('truth'+name))
  assert len(case['records'])==4
  for item in case['records']:
   r=item['spatial']
   v=[line for line in y if line[1]==item['k']]
   assert len(v)==601
   for key,col in [('carrier',3),('tag',5)]:
    ref=signal(z,col)
    obs=signal(v,col+7)
    if key=='tag':
     good=[]
     for a,b in zip(ref,obs):
      dots=[(b*(a*cmath.exp(1j*j*math.pi/4)).conjugate()).real for j in range(8)]
      good.append(dots.index(max(dots))==item['k'] and min(abs(a),abs(b))>=.0002)
     assert good.count(False)==r['full']['errors'] and good[-121:].count(False)==r['late']['errors']
    u=independent(obs);w=independent(ref);diff=[a-b for a,b in zip(u,w)]
    ss=regression(u)
    assert abs(max(map(abs,diff))-r[key]['drift'])<1.e-10
    rate=max(abs(regression(diff[i:i+101])/ss) for i in range(501))
    slope_max=max(slope_max,abs(rate-r[key]['local']))
 assert slope_max<1.e-9
 print('72 traces, independent local rate max discrepancy',slope_max)
if __name__=='__main__':
 stencil()
 check()
