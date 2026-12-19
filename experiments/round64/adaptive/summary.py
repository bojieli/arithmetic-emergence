from pathlib import Path
import json,math
data=json.loads(Path('results.json').read_text())
lines=['# Results of the energy-based reset','','Each time column counts correct readouts from four inputs. The old-only rows score the old answer. The joint score includes the projected intensity and blank gates and excludes overlapping detector positions. Blank phase scores ignore spatial gates.']
for z in data:
 speed=z['speed'];groups=z['summary']
 lines.extend(['',f'## Launch parameter {speed}','','| New b | Mask | +36 | +42 | +48 | +60 | Joint | Blank /16 |','|---|---|---:|---:|---:|---:|---|---:|'])
 print('speed',speed,'control repeat',z['max_delta'],'audit',z['audit'],'mask shift difference',z['max_weight_difference'])
 print('separation',[(x['time'],x['separation']) for x in groups[:4]])
 for mode in range(15):
  g=[x for x in groups if x['mode']==mode and x['blank']==0]
  blank=[x for x in groups if x['mode']==mode and x['blank']==1]
  assert len(g)==len(blank)==4
  n=sum(4 for x in g if x['eligible'])
  vals=[{None:'old only',2:'2',4:'−1'}[g[0]['b']],g[0]['mask'],*[x['correct'] for x in g],f"{sum(x['joint'] for x in g)}/{n}",sum(x['correct'] for x in blank)]
  lines.append('| '+' | '.join(map(str,vals))+' |')
 for mode in (0,1,2,3,4,5):
  group=[r for r in groups if r['mode'] in (mode,mode+6) and not r['blank']]
  print(mode,'direct,with controls,joint,eligible',*(sum(x[k] for x in group) for k in ['correct','comparison','joint']),4*sum(x['eligible'] for x in group))
 lines.extend(['','### Scope and cost of the intervention','','The energy terms are means over the four old inputs and all five phase settings. Weight and adjustment outside the packet are fractions of their respective totals across those cases. A dash indicates a zero denominator. The geometrical reference region has radius R+1.','','| Background | Mask | Weight | Outside weight | Outside adjustment | Mean ΔE | Mean Σ abs(ΔEᵢ) | Squared change |','|---|---|---:|---:|---:|---:|---:|---:|'])
 def frac(x,y):return f'{100*x/y:.4f}%' if y else '–'
 for r in z['cost']:
  if r['mask'] in ('untouched','solitary'):continue
  vals=['blank' if r['blank'] else 'carrier',r['mask'],f"{r['weight']:.2f}",frac(r['outside_weight'],r['weight']),frac(r['outside_change'],r['change']),*[f'{r[k]:.5g}' for k in ('signed','variation','change')]]
  lines.append('| '+' | '.join(map(str,vals))+' |')
 print('initial score',[(b,sum(x['correct'] for x in z['records'] if x['mode']==12 and x['blank']==b and x['t']==212)) for b in (0,1)])
Path('counts.md').write_text('\n'.join(lines)+'\n')
for r in (5,10):
 print('thresholds',r,[.55*math.exp(-t*t/10.1) for t in (r-1,r,r+1)])
