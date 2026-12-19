import json
data=json.load(open('summary.json'))
for rule,d in data.items():
 print(rule,d['reference_error'])
 for k in ('phase','slope','centroid'):
  q=d[k];rows=q['rows']
  print(k, *[round(q[h]*100,3) for h in ('rms','max_error','raw_rms','neutral_rms','plane_rms')],q['order'])
  print('observed',*[f"{r['observed']:.5g}" for r in rows.values()])
  print('error',*[round(r['error']*100,2) for r in rows.values()])
  print('off',*[round(r['zero_ratio']*100,3) for r in rows.values()])
