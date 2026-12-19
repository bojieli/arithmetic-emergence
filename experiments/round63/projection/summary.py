"""Generate tables and independently check taper mass by CPU lattice summation."""
import json,math,statistics
from pathlib import Path
z=json.loads(Path('results.json').read_text())
records=z['records']
groups=z['summary']
centroid=records[0]['w']
def mass(R):
 # Only a few lattice steps around the support can contribute.
 k=math.ceil(5*(R+1))
 a=0.
 for x in range(-k,k+1):
  for y in range(-k,k+1):
   for w in range(round(centroid)-k,round(centroid)+k+1):
    r=.2*math.sqrt(x*x+y*y+(w-centroid)**2)
    a+=1 if r<=R-1 else 0 if r>=R+1 else .5+.5*math.cos(math.pi/2*(r-R+1))
 return a
lines=['# Reset, control and delayed readings','','Each time entry counts the current target out of four. The old-only rows instead count successful reads of the old target. The joint columns include the spatial tests. The blank columns count decoded targets on identically driven empty backgrounds.','','| New b | Reset | +36 | +42 | +48 | +60 | Joint +42 | Joint all /16 | Blank +42 | Blank all /16 |','|---|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for m in range(15):
 g=[q for q in groups if q['mode']==m and not q['blank']]
 bl=[q for q in groups if q['mode']==m and q['blank']]
 assert len(g)==len(bl)==4
 vals=[{4:'−1',2:'2',None:'old only'}[g[0]['b']],g[0]['mask'],*[x['correct'] for x in g],g[1]['joint'],sum(x['joint'] for x in g),bl[1]['correct'],sum(x['correct'] for x in bl)]
 lines.append('| '+' | '.join(map(str,vals))+' |')
for r in (5,10):
 a=mass(r)
 for q in z['cost']:
  if str(r) in q['mask']:assert abs(q['weight']-a)<1e-5
 print('independent taper',r,a)
for m in (12,13,14):
 q=[x for x in records if x['mode']==m and not x['blank'] and x['t']==424]
 print('old-only',m,'shares',[round(x['share'],5) for x in q],'local', [round(x['local'],6) for x in q])
for row in z['cost'][:6]:
 print('energy',row)
Path('counts.md').write_text('\n'.join(lines)+'\n')
