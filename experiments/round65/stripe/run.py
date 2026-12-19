import math,cmath,json
from pathlib import Path
out={}
for l in Path('samples.txt').read_text().splitlines():
 v=l.split()
 mode,paired,a,b,t=map(int,v[:5])
 x,y,d=map(float,v[5:])
 z=complex(x,y)
 err=abs(math.remainder(cmath.phase(z)-4*math.pi*a*b/5,math.tau))
 hit=abs(z)>1e-24 and err<math.pi/5
 out.setdefault(str((mode,paired,t)),[]).append(dict(a=a,b=b,angle_error=err,mag=math.sqrt(abs(z)),correct=hit))
assert len(out)==384
for m in range(16):
 for p in (0,1):
  counts=[]
  for t in (1,2,3,4,6,8,12,18,24,36,48,60):
   rows=out[str((m,p,t))]
   assert len(rows)==30
   counts.append(sum(r['correct'] and r['a']>0 and r['b']>0 for r in rows))
  print(m,p,counts,max(r["mag"] for t in (1,2,3,4,6,8,12,18,24,36,48,60) for r in out[str((m,p,t))] if r["a"]<0))
Path('results.json').write_text(json.dumps(out,indent=1))
