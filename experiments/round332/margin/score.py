from choose import *
from collections import Counter
s=json.loads(Path('results.json').read_text())
w=json.loads(Path('attack.json').read_text())
for d,z in s.items():
 assert z['error']<1.e-7
 print('d',d,'row error',z['error'])
 for key,x in z['rows'].items():
  i=tags.index(r['ref'])
  def totals(v):
   return v[i],sum(q==1 for j,q in enumerate(v) if i!=j),len(v)-v.count(0),v.count(0)
  print(d,key,'target, fp, coverage, abstain',totals(x['states']),'without intervals',totals(x['nominal']))
 for q in w[d]:
  if 'score' in q:
   assert q['filtered']<=1.e-7 and q['score']['states']==[0,0]
   if q['kind']=='joint':assert q['direct']<=1.e-7
   print(d,'witness',q['kind'],q['tag'],len(q['freq']),q['direct'],q['filtered'],q['full'],q['intermediate'],math.sqrt(sum(p*i*i for p,i in zip(q['weights'],q['freq'])))*2*math.pi/120)
