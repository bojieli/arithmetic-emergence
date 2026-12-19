import json
from pathlib import Path
saved=json.loads(Path('results.json').read_text())
rows=[r for r in (saved['rows'] if isinstance(saved,dict) else saved) if r['N']]
lines=Path('nonlinear.log').read_text().splitlines()
assert len(lines)==48
out=[]
for i,line in enumerate(lines):
 j,p,d=line.split()
 assert int(j)==i
 r=rows[i%len(rows)]
 strength=10.**(-7+i//len(rows))
 v=float(p)
 assert float(d)<2
 out.append(dict(ppm=r['ppm'],N=r['N'],ticks=r['m']*8,order=r.get('order',r.get('n')),amp=strength,disp=float(d),expected=r['peak'],measured=v,error=abs(v/r['peak']-1)))
for a in sorted(set(v['amp'] for v in out)):
 s=[v for v in out if v['amp']==a]
 print(a,max(v['error'] for v in s),max(v['disp'] for v in s),[(v['N'],v['ppm'],v['measured']) for v in s if v['measured']>100])
Path('nonlinear.json').write_text(json.dumps(out,indent=1))
