"""Verify archived controls, exact matched preparation and origin checks."""
import json,sys
from pathlib import Path
out=json.loads(Path('results.json').read_text())
assert len(out)==48
strong=[q for n,q in out.items()if 'a0p'not in n and 'g0a'not in n]
weak=[q for n,q in out.items()if 'a0p'in n or 'g0a'in n]
assert len(strong)==32 and len(weak)==16
assert all(v['expected']<1e-20 for v in weak)
for k in ('primary','projection'):
    assert all(not v[k]['endpoint']and v[k]['accepted']==0 for v in strong)
for n,q in out.items():
    if 'g0a50'in n:
        assert Path(n+'.bin').read_bytes()==Path(n.replace('a50','a0')+'.bin').read_bytes()
    if n.endswith('n'):
        assert max(q['reversal'].values())<1.e-11
    assert q['charge']<1.e-12 and q['peak']<1
print('verified 48 trials, pulse-off, zero coupling and reflection controls')
