from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 for r in json.loads(f.read_text()):
  print(f.parts[1],f.stem,r['arm'],r['noise'],r['accepted'],r['exact'],r['mapping'] is not None)
