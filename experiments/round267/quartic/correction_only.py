"""Supplementary sign cycles with all three linear input fields removed."""
import acquire,json,subprocess
from pathlib import Path
from decimal import Decimal as D
from itertools import product
import sys
rows=json.loads(Path('schedule.json').read_text())
cases=[r for r in rows if r['group']=='primary']
def masked(r):
    waves=[v[:3]+4*[0.] if j<3 else v for j,v in enumerate(r['modes'])]
    return ' '.join(map(str,[r['i'],r['n'],r['N'],r['gamma']]+sum(waves,[])))+'\n'
if '--acquire' in sys.argv:
    with open('raw_correction.txt','x') as out:
        subprocess.run(acquire.cmd(),input=''.join(map(masked,cases)),text=True,stdout=out,check=True)
v={tuple(map(int,z[:5])):D(z[5]) for z in map(str.split,Path('raw_correction.txt').read_text().splitlines())}
assert len(v)==12*11*len(cases)
out=[]
for r in cases:
    i=r['i']
    rowsig=list(product((1,-1,0),(1,-1),(1,-1)))
    E=lambda s,t:v[i,*s,t]
    obs=[float(sum((E(s,t)-E(s,0))*s[1]*s[2]*(1 if s[0] else -2) for s in rowsig)/8) for t in [1<<j for j in range(10)]]
    old=json.loads(Path('results.json').read_text())[i]
    out.append(dict(i=i,response=obs,peak=max(map(abs,obs)),fraction=max(map(abs,obs))/max(map(abs,old['expected']))))
print(max(r['fraction'] for r in out))
Path('correction.json').write_text(json.dumps(out,indent=2)+'\n')
