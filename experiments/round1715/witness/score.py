import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round1693/memory')/f
 ok=ref.exists() and all(r['valid'] for r in json.loads(ref.read_text()))
 print(f.stem,ok,*[(w,x,y,min(x,y)>0) for w,x,y in json.loads(f.read_text())])
