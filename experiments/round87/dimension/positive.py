from pathlib import Path
import json
from dircases import graph
out={}
for line in Path('positive.txt').read_text().splitlines():
 k,n,count,*z=line.split()
 A,B,C,D,E=map(float,z)
 ratio=C*D**2/(B**2*E)
 out.setdefault(k,[]).append(dict(N=int(n),npoints=int(count),K=A,B=B,C=C,D=D,E=E,ratio=ratio))
groups=graph()
primary={r['id']:r['ratio'] for r in json.loads(Path('direction.json').read_text()) if r['m']==600}
for d in (2,3,4):
 vals=[(k,v[-1]['ratio']) for k,v in out.items() if groups[k]['d']==d and groups[k]['mode']==0]
 print(d,min(v for k,v in vals),max(v for k,v in vals),max(abs(v-primary[k]) for k,v in vals))
for k in ('r02','r03','r11','mixr01','radial'):print(k,out[k][-1]['ratio'],primary[k])
print(max(abs(v[0]['ratio']/v[-1]['ratio']-1) for v in out.values()))
Path('positive.json').write_text(json.dumps(out,indent=1)+'\n')
