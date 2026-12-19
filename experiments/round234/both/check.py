from pathlib import Path
import json,sys
def get(k):return json.loads(Path(k).read_text())
q=get('results.json');b=get(sys.argv[1]) if len(sys.argv)>1 else q
for d,v in q.items():
 T=20*int(d)
 for r in get('ranks.json')[d]:
  assert r['ranks']==dict(both_sum=[T,T+1],both_pair=[2*T-3,2*T-2])
 for tag,x in v.items():
  y=b[d][tag]
  assert abs(x['contrast']-y['contrast'])<1.e-9
  assert abs(x['joint']-y['joint'])<.001
  if '_' not in tag:assert y['common']>8860
  if tag.endswith('pair'):assert abs(y['contrast'])<1.e-6
print('R234 checks passed')
