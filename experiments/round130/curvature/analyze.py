import json
from pathlib import Path
data=json.loads(Path('bands.json').read_text())
allrows=data['rows']
def group(x):return (x['r'],x['hi'],x['blend'],x['axis'],x['p'])
free={group(x):x for x in allrows if not x['bias']}
rest=[x for x in allrows if not x['p']]
origin=[x for x in rest if not x['bias']]
moving=[x for x in allrows if x['p'] and x['bias']]
def projection_error(x):
 prev=free[group(x)]
 return abs((x['omega']-prev['omega'])/(x['projection']-prev['projection'])-1)
def error(x,k):return abs(x['coarse'][k]/x['fine'][k]-1)
out=dict(count=len(allrows),nrest=len(rest),min_signature=min(x['min_signature'] for x in allrows),
 min_Ksign=min(x['Ksign'] for x in allrows),min_gap=min(x['gap'] for x in allrows),max_stability=max(x['stability'] for x in allrows),
 rest_leakage=max(x['outside'] for x in rest),moving_leakage=max(x['outside'] for x in moving),
 max_comm=max(x['commutator'] for x in allrows),projection_error=max(map(projection_error,moving)),
 energy_min=min(x['invariant']['energy_min'] for x in origin),energy_defect=max(x['invariant']['defect'] for x in origin),
 slope_error=max(abs(x['fine']['slope']/x['invariant']['slope']-1) for x in origin),
 curvature_error_W=max(abs(x['fine']['curvature']/x['invariant']['W_curvature']-1) for x in origin if x['axis']==2),
 resolution={k:max(error(x,k) for x in rest) for k in ('slope','curvature','acceleration')},
 min_signed_response=min((1-2*x['hi'])*x['fine']['acceleration'] for x in rest),
 nwrong_sign=sum((1-2*x['hi'])*x['fine']['acceleration']<=0 for x in rest),
 first_order_W={str((x['r'],x['hi'],x['blend'])):-x['invariant']['W_curvature']*x['invariant']['slope'] for x in origin if x['axis']==2})
print(json.dumps(out,indent=1))
Path('summary.json').write_text(json.dumps(out,indent=1))
