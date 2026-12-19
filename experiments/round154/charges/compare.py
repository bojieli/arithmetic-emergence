import json
from pathlib import Path
v=json.loads(Path('results.json').read_text())
p=json.loads(Path('paired.json').read_text())
c=json.loads(Path('predictions.json').read_text())
rows=[]
for a,b,(i,j) in zip(v['pairs'],p['dv']['pairs'],[(2,5)]*3+[(0,6)]*3+[(3,7)]*3):
 d=str(a['distance'])
 r=c[j]['calculations'][d]['source']/c[i]['calculations'][d]['source']
 rows.append(dict(width=a['width'],d=int(d),direct=a['ratio'],paired=b['ratio'],forecast=r,direct_error=a['ratio']/r-1,paired_error=b['ratio']/r-1,common=a['symmetric']<=.1,common_paired=b['symmetric']<=.1))
Path('ratios.json').write_text(json.dumps(rows,indent=2)+'\n')
for k in ('direct','paired','direct_error','paired_error'):
 print(k,min(r[k] for r in rows),max(r[k] for r in rows))
for k in ('common','common_paired'):print(k,sum(r[k] for r in rows))
print([(x['width'],x['Efree'],x['energy']) for x in c])
