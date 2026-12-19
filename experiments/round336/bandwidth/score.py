import json
from pathlib import Path
for fn in ('fixed','wide'):
 solutions=json.loads(Path(fn+'.json').read_text())
 controls=json.loads(Path(fn+'_checks.json').read_text())
 print(fn,'d K assignment lower upper check_error peak curvature gradient W_cost')
 for d,G in solutions.items():
  for K,g in G.items():
   assert len(g)==(168 if fn=='fixed' else 2)
   key=min(g,key=lambda k:g[k]['upper'])
   v=g[key];c=controls[d][K];assert c['key']==key
   obs=max(map(abs,c['history']));err=abs(obs-v['upper'])
   assert err<5.e-10 and len(c['history'])==2*(160*int(d)+1)
   for pair,z in g.items():
    assert z['lower']<=z['upper']+1.e-12
    assert abs(sum(z['weights'].values())-1)<1.e-10
    assert min(z['weights'].values())>=0 and sum(map(abs,z['dual'].values()))<=1+1.e-10
   print(d,K,key,*('%.10g'%x for x in [min(z['lower'] for z in g.values()),obs,err,v['peak'],v['curvature'],v['gradient'],v['dirichlet']]))
