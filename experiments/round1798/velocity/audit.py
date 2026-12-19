from pathlib import Path
import json
for f in sorted(Path('results/1775').glob('*/1.5_0.5_0.125*.out')):
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  q={(r['arm'],r['pullback']):r for r in rows if r['site']==site and r['width']==3456 and r['lag']==32}
  print(f.stem,site,all(x['valid'] for x in q.values()),*[round(q[i,True]['direct'][0]/q[i,False]['direct'][0],5) for i in [3,4]])
