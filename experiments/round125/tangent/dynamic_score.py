from pathlib import Path
from statistics import fmean
import json
d=json.loads(Path('summary.json').read_text())
p=json.loads(Path('retarded.json').read_text())
s=json.loads(Path('forecast.json').read_text())
keys=('phase','slope','centroid')
def ratios(a,b):return {k:a[k]/b[k]-1 for k in keys}
out=dict(quadrature=ratios(p['8.5']['56'],p['8.5']['check']),
   front=ratios(p['8.5']['56'],s['8.5']['56']['taper']),
   volume={k:ratios(s['10']['48'][a],s['10']['48'][b]) for k,a,b in [('taper','taper','large'),('bare','bare','large_bare')]})
groups={'blind':{},'diagnostic':{}}
for key,row in d['rows'].items():
 w,r=key.split('@')
 g='diagnostic' if r=='48' else 'blind'
 groups[g][key]=ratios({k:row[k]['value'] for k in keys},p[w][r])
for g,rows in groups.items():
 out[g]=dict(rows=rows,rms={k:fmean(v[k]**2 for v in rows.values())**.5 for k in keys})
print(out)
Path('dynamic.json').write_text(json.dumps(out,indent=1))
