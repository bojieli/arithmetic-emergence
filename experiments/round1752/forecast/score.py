from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 assert len(rows)==4
 for r in rows:
  g=r['metrics']
  assert len(g)==5
  gate=all(x['valid'] and x['forward'] for x in g)
  ppm=max(max(x['short']) for x in g)
  print(f.stem,r['site'],r['n'],gate,gate and r['ratio'] is not None and r['ratio']<.5,gate and ppm<=500,r['ratio'],r['alternating'],r['reversed'],ppm,max(max(x['long']) for x in g),max(x['peak'] for x in g))
