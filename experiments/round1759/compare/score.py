from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round1751/train/results')/f.parent.name/f.name.replace('1.5_','1.25_',1)
 rows=json.loads(f.read_text())
 assert len(rows)==10 and all(r['reference']==json.loads(ref.read_text())['sha256'] for r in rows)
 for r in rows:print(f.stem,r['site'],r['i'],r['gate'],*[max(s) for s in r['single']],max(r['cross']),*r['peak'])
