import json
from pathlib import Path
D=json.loads(Path('dual.json').read_text());H=json.loads(Path('candidates.json').read_text());I=json.loads(Path('independent.json').read_text())
print('neutral V lower raw_lower upper raw_upper pair target_gradient alt_gradient target_peak alt_peak maxerr')
for key,g in D.items():
 neutral,V=map(int,key.split('/'))
 assert len(g)==168
 for pair,v in g.items():
  assert sum(map(abs,v['w'].values()))<=1+1.e-11
  if pair in I[key]:assert I[key][pair]>=v['lower']-1.e-9
 for pair,z in H[key].items():
  for y in (z['target'],z['alternate']):
   assert abs(sum(y['p'].values())-1)<1.e-10 and sum(map(abs,y['p'].values()))<=V+1.e-10
   assert 1-1.e-10<=y['amplitude']<=y['peak_bound']+1.e-10 and max(map(int,y['p']))<=80
  assert abs(z['directpeak']-z['sample'])<1.e-11 and z['sample']<=z['upper'] and z['upper']>=g[pair]['lower']
 def easier(k):
  i,j=map(int,k.split('/'))
  return i<=neutral and j>=V
 def harder(k):
  i,j=map(int,k.split('/'))
  return i>=neutral and j<=V
 lower=max(min(v['lower'] for v in t.values()) for k,t in D.items() if easier(k))
 upper=min(min(v['upper'] for v in t.values()) for k,t in H.items() if harder(k))
 pair=min(H[key],key=lambda x:H[key][x]['upper']);z=H[key][pair]
 assert lower<=upper
 print(neutral,V,'%.10g'%lower,'%.10g'%min(v['lower'] for v in g.values()),'%.10g'%upper,'%.10g'%z['upper'],pair,*('%.7g'%z[q][s] for s in ('gradient','amplitude') for q in ('target','alternate')),max(v['directerr'] for v in H[key].values()))
