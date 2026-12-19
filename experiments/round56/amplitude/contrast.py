"""Compare trial amplitudes while explicitly checking speed mismatch."""
from pathlib import Path
import json,math,statistics
def compare(root):
 rows=json.loads((root/'results.json').read_text())['runs']
 targets=json.loads((root/'targets.json').read_text()) if (root/'targets.json').exists() else []
 groups={}
 for r in rows:
  m,s,k,L,A=r['cfg']
  tag=next((t for a,t,z in targets if z==k and a==A),k)
  groups.setdefault((m,s,L,tag),{})[A]=r
 out=[]
 for key,g in groups.items():
  assert len(g)==3
  a,b=g[.8],g[1.2]
  v=[g[A]['late_speed'] for A in [.8,1,1.2]]
  p=[math.sqrt(1-w*w/(1+.01/key[1]**2)) for w in v]
  def contrast(j,method='observed'):
   def rate(r):return r['metrics']['early']['slopes'][j][method]
   return rate(a)/rate(b)-1
  out.append(dict(key=key,usable=all(not r['failures'] for r in g.values()),early=[g[A]['early_speed'] for A in [.8,1,1.2]],late=v,
      expected_from_speed=p[0]/p[2]-1,observed=[contrast(j) for j in (0,1)],predicted=[contrast(j,'predicted') for j in (0,1)],
      normalized=[(1+contrast(j))*p[2]/p[0]-1 for j in (0,1)]))
 (root/'contrasts.json').write_text(json.dumps(out,indent=2)+'\n')
 print(root,len(groups))
 for r in out:
  if targets or r['key'][:3]==(5,16,640):print(r)
if __name__=='__main__':
 for root in [Path('matched'),Path('.')]:
  if (root/'results.json').exists():compare(root)
