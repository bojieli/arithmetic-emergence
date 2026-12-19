from score import *
def test():
 for f in ['protocol','freeze','analysis','common']:verify(f)
 rawdata=Path('predictions.json').read_bytes()
 assert rawdata==forecasts()
 runs=json.loads(Path('results.json').read_text())
 assert runs['complete'] and len(runs['runs'])==18
 maximum=0.;count=0;minimum=float('inf')
 for p,record in zip(json.loads(rawdata),runs['runs']):
  ctr,pilot,x=raw(p)
  m=signal(pilot[-601:],6)
  template=[complex(*z) for z in p['curves']['projected']]
  for e in record['records']:
   R,k=e['R'],e['k']
   pred=e['metrics']['projected']['late']
   y=signal(x[R,k],6)
   diff=abs(y[0]-.5*m[0]*cmath.exp(1j*k*math.pi/4))
   maximum=max(maximum,diff)
   assert diff<1.e-12
   n=0
   for u,r in zip(y[480:],template[480:]):
    products=[(u*(r*cmath.exp(1j*q*math.pi/4)).conjugate()).real for q in range(8)]
    best=max(range(8),key=products.__getitem__)
    minimum=min(minimum,max(products)-sorted(products)[-2])
    n+=int(best==k and abs(u)>=.0002 and abs(r)>=.0004)
   assert n==pred['correct']
   # Independent ordinary least squares using actual sampled times.
   for i,j in enumerate([4,6]):
    z=signal(x[R,k],j)
    a=list(accumulate([cmath.phase(b*a.conjugate()) for a,b in zip(z,z[1:])],initial=0.))
    ts=[.2*i-60 for i in range(601)]
    v=sum(t*r for t,r in zip(ts,a))/sum(t*t for t in ts)
    assert abs(v-e['clocks'][i]['rate'])<1e-11
   count+=1
 assert count==180
 print('traces',count,'max launch error',maximum,'minimum dot gap',minimum)
if __name__=='__main__':test()
