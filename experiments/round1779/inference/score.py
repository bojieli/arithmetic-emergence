from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 assert len(rows)==30
 same=json.loads((Path('../../round1778/cadence/results')/f.parent.name/f.name).read_text())['overlap']<1e-10
 ref=Path('../../round1763/walk/results/1762')/f.parent.name/f.name
 if ref.exists():
  for a,b in zip(rows[:10],json.loads(ref.read_text()),strict=True):
   assert all(a[k]==b[k] for k in ['arm','noise','accepted','exact'])
 for r in rows:print(f.stem,same,*[r[k] for k in ['arm','noise','dt','accepted','exact','error','physical','joint']])
