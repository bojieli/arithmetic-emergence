import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 for r in json.loads(f.read_text()):
  if 'both' not in r:print(f.stem,r['site'],False);continue
  b=r['both']
  passed=r['valid'] and max(b[:2])<.35 and b[2]<min(r['single'][2],r['slow'][2])
  print(f.stem,r['site'],passed,r['valid'],*[round(x,6) for x in [*b,r['single'][2],r['slow'][2],*r['projection']]])
