from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 assert len(rows)==10
 for r in rows:print(f.stem,*[r[k] for k in ['arm','noise','joint','physical','accepted','exact','gap','error','rank']])
