from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 for r in json.loads(f.read_text()):
  print(f.stem,r['site'],r['valid'],*[round(r.get(k,-1),5) for k in ['omega','single','slow','simple','both','projection']])
