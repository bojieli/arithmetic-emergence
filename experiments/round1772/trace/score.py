from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 assert len(rows)==4
 ref=Path('../../round1770/dilation/results/1767')/f.parent.name/f.name
 if ref.exists():
  for r,s in zip(rows[:2],json.loads(ref.read_text())[:2]):
   assert abs(max(r['full'][2])-max(s['full'][2]))<1e-6
 for a,b in zip(rows[:2],rows[2:]):
  x=max(a['full'][2]);y=max(b['full'][2])
  print(f.stem,a['i'],a['valid'] and b['valid'],x,y,y/x if x else None,ref.exists())
