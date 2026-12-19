from original_bounds import endpoint,interval,band,C,D,eps
from pathlib import Path
import json
cases=json.loads(Path('results.json').read_text())
ll,lu=band(1)
assert ll<lu and lu-ll<D('1e-16')
def ratio(t):return interval(endpoint(t-D('1e-16')),endpoint(t+D('1e-16')))
lo,hi=ll,C-ll
def certify(name):
 v=cases[name];a=D(str(v['a']));s=D(str(v['scale']))
 m=D(str(v['low'][1]))
 assert m>C-lu-D('4')
 h=C-lu
 left=ratio(ll);right=ratio(h);inter=ratio(m)
 if name=='balanced':
  # F(m) <= (1-m/H) + m/H F(H)
  t=m/hi
  lower=(1/inter[1]-(1-t)-t/right[0])/(1/inter[1]+t/right[0])
 else:
  # F(m) below the chord between the two endpoints
  t=(m-lu)/(hi-ll)
  val=(1-t)/left[0]+t/right[0]
  lower=(1/inter[1]-val)/(1/inter[1]+val)
 target=D(str(v['error']))+D('.000002')
 stack=[(endpoint(lo),endpoint(hi))]
 count=0;peak=D(0)
 while stack:
  l,r=stack.pop()
  x,y=interval(l,r)
  bound=max(1-x*s*(1-a*r[0]/C),y*s*(1-a*l[0]/C)-1)+D('1e-17')
  if bound<=target:
   peak=max(peak,bound);count+=1
  else:
   assert r[0]-l[0]>D('1e-12')
   mid=endpoint((l[0]+r[0])/2)
   stack.extend([(l,mid),(mid,r)])
 assert lower>0 and lower<peak and peak-lower<D('.0000021')
 print(name,lower,peak,count,flush=True)
 return dict(lower=str(lower),upper=str(peak),cells=count)
if __name__=='__main__':Path('certificate.json').write_text(json.dumps({n:certify(n) for n in ['balanced','free']},indent=1))
