import json
from pathlib import Path
r=json.loads(Path('results.json').read_text())['rows']
v=Path('wide.txt').read_text().splitlines()
assert v.pop(0).endswith('64')
assert len(r)==len(v)
assert [list(map(float,s.split())) for s in Path('requests.txt').read_text().splitlines()]==[x['request'] for x in r]
out=dict(max_rel=max(abs(float(l.split()[2])/x['peak']-1) for l,x in zip(v,r)),log_error=max(abs(float(l.split()[3])-x['loggain']) for l,x in zip(v,r)))
print(out)
Path('check.json').write_text(json.dumps(out,indent=1))
