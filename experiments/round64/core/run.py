import math,cmath,json
from pathlib import Path
out={}
for l in Path('samples.txt').read_text().splitlines():
 v=l.split()
 L,a,b,t=map(int,v[:4])
 x,y,d=map(float,v[4:])
 z=complex(x,y)
 err=abs(math.remainder(cmath.phase(z)-4*math.pi*a*b/5,math.tau))
 hit=abs(z)>1e-24 and err<math.pi/5
 out.setdefault(str((L,t)),[]).append(dict(a=a,b=b,angle_error=err,mag=math.sqrt(abs(z)),correct=hit))
assert len(out)==48
for key,rows in out.items():
 assert len(rows)==25
 print(key,sum(a['correct'] for a in rows),'%.3g'%max(a['angle_error'] for a in rows),'%.2g'%min(a['mag'] for a in rows))
Path('results.json').write_text(json.dumps(out,indent=1))
