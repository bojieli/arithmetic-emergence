from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 assert len(rows)==4
 for r in rows:
  print(f.parts[1],f.stem,r['i'],r['valid'],*[round(max(v),6) for v in [*r['full'],*r['amp'],r['late']]])
