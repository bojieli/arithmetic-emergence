import json,math,statistics
from pathlib import Path
rows=json.loads(Path('predictions.json').read_text())
def stat(v):
 a=list(v)
 return dict(n=len(a),rms=math.sqrt(statistics.mean(x*x for x in a)),maximum=max(map(abs,a)))
for r in rows:
 k,B=r['close'],r['B']
 far=r['d']>=54
 d=r['F']/k-int(not far)
 osc=(math.sin(64*B)-math.sin(56*B))/(8*B)
 q=r['Q']/k/B**2
 r.update(leading=d,corrected=d+(q if r['j']<4 else osc),identity=r['J']/k-int(not far),group='far' if far else 'moving' if r['j']<4 else 'stationary')
checks={k:stat(x[k] for x in rows) for k in ('identity','quad')}
summary={}
print(checks)
for g in ['moving','stationary','far']:
 for L in [8,16,32,64,128]:
  x=[r for r in rows if (r['group'],r['L'])==(g,L)]
  s={k:stat(r[k] for r in x) for k in ('leading','corrected') if k=='leading' or g!='far'}
  if g!='far':s['gain']=s['leading']['rms']/s['corrected']['rms']
  summary[f'{g}_{L}']=s
  print(g,L,s['leading']['rms'],s['leading']['maximum'],s.get('gain'))
Path('results.json').write_text(json.dumps(dict(rows=rows,checks=checks,summary=summary),indent=2)+'\n')
