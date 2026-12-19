"""Exploratory repeat of sign scaling on strictly isolated larger-amplitude pairs."""
import json
from pathlib import Path
q=json.loads(Path('odd.json').read_text())
z=json.loads(Path('results.json').read_text())
r={}
for g,a in q.items():
    assert a['0.1']['eligible']and a['0.2']['eligible']
    rr=r[g]={}
    for k in ('Dodd',*a['0.1']['diagnostics'].keys()):
        def term(v):
            u=a[v]
            return u['Dodd']if k=='Dodd'else u['diagnostics'][k]['Todd']
        rr[k]=abs(term('0.1')/term('0.2'))
    print(g,rr)
for channel in ('tile','point'):
    shots=[item[channel]for item in z.values()if item[channel]['eligible']]
    assert len(shots)==20
    for osc in ('primary','projection'):
        print(channel,osc,'max age change using 6 points',max(abs(y[osc]['final']-y['six'][osc]['final'])for y in shots))
    print('relative drift',min(y['drift']for y in shots),max(y['drift']for y in shots))
Path('strict.json').write_text(json.dumps(r,indent=1)+'\n')
