"""Post hoc orthogonal decomposition of squared adjustments, at matched pre-action states."""
from pathlib import Path
import math,json,statistics
def load(file):
 s=json.loads(Path(file).read_text())
 return {(a['blank'],a['a'],a['mode'],q['phase']):q for a in s['work'] for q in a['scans']}
A=load('../../round62/reset/results.json');B=load('results.json')
assert set(A)==set(B) and len(A)==600
out=[]
for b in (0,1):
 for m in (1,2,3,4):
  keys=[k for k in A if k[0]==b and k[2]==m]
  assert len(keys)==20
  assert all(abs(A[k]['before']-B[k]['before'])<1e-6 for k in keys)
  assert all(A[k]['change']>=B[k]['change']-1e-8 for k in keys)
  def ratio(field):return math.fsum(B[k][field] for k in keys)/math.fsum(A[k][field] for k in keys)
  row=dict(blank=b,mode=m,projected_fraction=ratio('change'),extra_neutral_fraction=1-ratio('change'),net_absolute_ratio=ratio('absolute'),local_variation_ratio=ratio('variation'))
  out.append(row);print(row)
Path('decomposition.json').write_text(json.dumps(out,indent=1)+'\n')
