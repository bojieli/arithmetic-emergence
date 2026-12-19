import sys,json
from pathlib import Path
x={}
for line in sys.stdin:
 v=line.split();m,q,a,b,j=map(int,v[:5])
 if (m,q,a) == (5,2,2) and b in (0,3):x.setdefault(b,[]).append(float(v[36]))
print(x)
assert len(x[0])==len(x[3])==5
assert max(abs(y-x[0][(j+3)%5])for j,y in enumerate(x[3]))<1e-13
Path('example.json').write_text(json.dumps(x,indent=1))
