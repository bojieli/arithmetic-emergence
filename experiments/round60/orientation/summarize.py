"""Score every fixed instrument separately with the same volume and blank gates."""
from pathlib import Path
from statistics import median
import json
def score(data):
 out=[]
 labels=['W','X','diagonal']
 methods=['original','W','X','plus','minus','along','across','point','radial','symmetric']
 for r in data:
  if r['m']!=300:continue
  for k in methods:
   for t in [0]+list(range(36,61,3)):
    group=[x for x in r['rows'] if t==0 or x['time']==t]
    wave=[x for x in group if not x['blank']]
    blank=[x for x in group if x['blank']]
    def good(x):return x['readers'][k]['correct']
    assert len(wave)==len(blank)==(225 if not t else 25)
    nz=[x for x in wave if x['a']*x['b']%5]
    out.append(dict(direction=labels[r['axis']],reader=k,time=t,n=len(wave),nz=len(nz),direct=sum(map(good,wave)),blank=sum(map(good,blank)),nonzero=sum(map(good,nz)),joint=sum(good(x) and x['spatial'] for x in wave),coherence=median(x['readers'][k]['coherence'] for x in wave)))
  print(labels[r['axis']],[(x['reader'],x['direct'],x['blank'],x['joint']) for x in out if x['direction']==labels[r['axis']] and x['time']==0])
 lines=['# Position-based detectors over nine times','','Each heading has 225 carrier cases, including 144 with nonzero products. Each case also has a matched blank. The joint count requires the original spatial gates and phase recovery. The along and across choices require heading information.','','| Heading | Reader | Correct | Nonzero correct | Blank correct | Joint | Median coherence |','|---|---|---:|---:|---:|---:|---:|']
 for z in out:
  if z['time']:continue
  vals=[z['direction'],z['reader'],*[z[k] for k in ('direct','nonzero','blank','joint')],f"{z['coherence']:.5f}"]
  lines.append('| '+' | '.join(map(str,vals))+' |')
 for k in methods:
  panel=[x for x in out if x['reader']==k and x['time']==0]
  print(k,*[sum(x[f] for x in panel) for f in ('direct','nonzero','blank','joint')])
 if len(data)==4:
  Path('counts.md').write_text('\n'.join(lines)+'\n')
  Path('summary.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':score(json.loads(Path('results.json').read_text()))
