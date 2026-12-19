"""A posteriori impossibility check for independent real channel gain calibration."""
import math,json
from pathlib import Path
z=json.load(open('results.json'))['panels']
out=[]
for panel in z:
 for bl in (0,1):
  g=[r for r in panel['records'] if r['offset']==0 and r['blank']==bl and r['a']>0 and r['b']>0]
  assert len(g)==144
  h=[r['im']*math.sin(4*math.pi*r['a']*r['b']/5)/(r['power1']+r['power2']) for r in g]
  same=sum(q>1e-10 for q in h);opposite=sum(q< -1e-10 for q in h)
  bound=144-min(same,opposite)
  assert all((not r['correct']) or score>=-1e-10 for r,score in zip(g,h))
  item=dict(rule=panel['rule'],blank=bl,positive=same,negative=opposite,indeterminate=144-same-opposite,upper_nonzero=bound)
  out.append(item);print(item)
Path('signs.json').write_text(json.dumps(out,indent=1)+'\n')
lines=['# Odd-channel measurements','','All decision counts are over 225 readings per configuration, of which 144 have nonzero targets. The reverse column uses conjugated orientation on those 144. The last column requires all nine times for a given operand pair.','','| Preparation | Background | Offset | Correct | Nonzero | Reversed nonzero | Invalid | All times /25 |','|---|---|---:|---:|---:|---:|---:|---:|']
for p in z:
 for r in p['summary']:
  vals=['matched' if r['rule'] else 'impulse','blank' if r['blank'] else 'carrier',{-1:'−π/4',0:'0',1:'π/4'}[r['offset']],*[r[k] for k in ('correct','nonzero','reverse_nonzero','invalid','always')]]
  lines.append('| '+' | '.join(map(str,vals))+' |')
Path('counts.md').write_text('\n'.join(lines)+'\n')
