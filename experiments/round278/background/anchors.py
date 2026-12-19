from pathlib import Path
import json
s=Path('../../round266/mixed')
prior=json.loads((s/'schedule.json').read_text())
new=json.loads(Path('schedule.json').read_text())
def match(a,b):
    return all(a[k]==b[k] for k in a if k not in ('i','group'))
corr={r['i']:next(x['i'] for x in new if x['group']=='anchor' and match(r,x)) for r in prior if any(x['group']=='anchor' and match(r,x) for x in new)}
assert len(corr)==12
Path('anchor.txt').write_text(''.join(str(corr[int(l.split()[0])])+' '+l.split(' ',1)[1]+'\n' for l in (s/'raw.txt').read_text().splitlines() if int(l.split()[0]) in corr))
