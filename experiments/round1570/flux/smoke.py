from pathlib import Path
import json,tempfile
from evaluate import evaluate
a=json.loads(Path('/tmp/ae1569-smoke.json').read_text())
a['checked']=False
for r in a['rows']:r.update(initialCharge=None,initialInternal=None)
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'control.json'
 p.write_text(json.dumps(a))
 rows,pairs=evaluate(p,2/3,3701)
 assert all(r['shared'] and abs(r['sharedGap']-.00945769432655652)<1e-8 for r in rows)
 assert all(r['rms']==r['peak']==r['centered']==0 for r in pairs)
 print(pairs)
