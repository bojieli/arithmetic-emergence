from pathlib import Path
import json
z=json.loads(Path('results.json').read_text())
lines=['# Post-write tick 20','','The drive column reports physical source strength. Nulls counts false activations among 11 single-operand and no-operand controls. Root amplitude is the square root of the magnitude of the averaged complex square. The threshold is 2 × 10⁻¹⁰. Every full pass requires all 25 products and all 11 null controls.','','| Envelope | Drive | Detector | Reader | Hits /25 | Nonzero /16 | Missing | Nulls | Min amplitude | Max amplitude | Max null | Passed ticks |','|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|']
for p in z['panels']:
 for g in p['groups']:
  if g['method']=='connected':continue
  r=g['history'][19];u=r['scores'][1]
  row=[['extended','hard','taper'][p['profile']],2*p['sign'],g['window'],g['method'],*[u[k] for k in ('hits','nz','missing','false')],*[f"{r[k]:.4g}" for k in ('minimum','maximum','null_max')],', '.join(map(str,g['passes'][1])) or 'none']
  lines.append('| '+' | '.join(map(str,row))+' |')
  if p['profile'] and g['window']=='outside':
   print(p['profile'],p['sign'],g['method'],[(x['hits'],x['false']) for x in r['scores']])
Path('counts.md').write_text('\n'.join(lines)+'\n')
