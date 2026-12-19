from score import *
from copy import deepcopy
for f in Path('../../round1429/orthogonal/results').glob('*/*.out'):
 old=json.loads(f.read_text())
 a=deepcopy(old)
 a['metrics']=dict(early=0.,late=0.,earlyMax=0.,lateMax=0.)
 a['rows'][24:]=deepcopy(a['rows'][8:24])
 for j,r in enumerate(a['rows']):
  if j>=24:r['component']='reflected'
  for k in ['Odd','Even']:r['reflect'+k]=r['full'+k]
 checks,g=evaluate(f.name,a,old)
 assert all(r['stable'] and r['same'] for r in g)
 a['metrics']['late']=.5
 assert not evaluate(f.name,a,old)[1][0]['stable']
 for i in [24,32]:a['rows'][i]['charge0']+=.001
 try:evaluate(f.name,a,old)
 except AssertionError:pass
 else:raise ValueError
 for i in [24,32]:a['rows'][i]['charge0']-=.001
 a['rows'][24]['initial']+=.001
 try:evaluate(f.name,a,old)
 except AssertionError:pass
 else:raise ValueError
 print(f.name,len(checks))
