from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  a,b=[r for r in rows if r['site']==site]
  print(f.parts[1],f.stem,site,a['valid'] and b['valid'],*[round(x,3) for x in a['peak']+b['peak']])
