import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round1745/transfer')/f
 data=json.loads(f.read_text())
 if ref.exists():
  clean=[r for r in json.loads(ref.read_text()) if r['n']==6 and r['site']=='sensor']
  for r in data:
   if 'clean' in r:
    assert abs(max(clean[r['arm']]['short'])-r['cleanShort'])<1e-5
    assert abs(max(clean[r['arm']]['long'])-r['clean'])<1e-5
 for noise in (1e-6,1e-5):
  rows=[r for r in data if r['noise']==noise]
  assert len(rows)==5
  print(f.parts[1],f.stem,noise,ref.exists(),[r['arm'] for r in rows if not r.get('passed')],*[max((r[k] for r in rows if k in r),default=None) for k in ('short','maximum','deviation','peak')])
