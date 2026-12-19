import json
from pathlib import Path
D=json.loads(Path('signed.json').read_text());H=json.loads(Path('witness.json').read_text())
print('detectors V lower raw_lower witness upper curvature gradient peak peak_cap max_propagation_error')
for key,g in D.items():
 det,V=key.split('/');V=float(V)
 assert len(g)==168
 for pair,v in g.items():assert sum(map(abs,v['w'].values()))<=1+1.e-11
 for pair,z in H[key].items():
  assert abs(sum(z['p'].values())-1)<1.e-11 and sum(map(abs,z['p'].values()))<=V+1.e-11
  assert abs(z['directpeak']-z['sample'])<1.e-11 and z['sample']<=z['upper'] and z['upper']>=g[pair]['lower']
  assert 1-1.e-10<=z['amplitude']<=z['peak_bound']+1.e-10
  assert max(map(int,z['p']))<=80
 # Any lower bound for larger V holds for the nested smaller set.
 raw=min(v['lower'] for v in g.values())
 lower=max(min(v['lower'] for v in t.values()) for k,t in D.items() if k.startswith(det+'/') and float(k.split('/')[1])>=V)
 pair=min(H[key],key=lambda x:H[key][x]['upper']);z=H[key][pair]
 assert lower<=z['upper']
 print(det,V,'%.9g'%lower,'%.9g'%raw,pair,*('%.9g'%z[q] for q in ('upper','curvature','gradient','amplitude','peak_bound')),max(v['directerr'] for v in H[key].values()))
