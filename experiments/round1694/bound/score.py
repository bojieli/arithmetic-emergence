from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 print(f)
 for r in json.loads(f.read_text()):
  print(r['site'],r['mode'],r['lag']//2,r['avg'],r['valid'],*[round(max(0,r[k][0]),3) for k in ['nested','smooth']],r['smooth'][1:4])
