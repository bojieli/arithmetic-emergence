import json,numpy as np
d=json.load(open('results.json'))
v=d['records']
z=[x for x in v.values() if x['j']==2]
for x in z:
 r=v[x['group']+'_0_0']
 print(x['name'], 'E',x['energy0'],'Erest',r['energy0'],'freq',x['late']['phase'],'rest',r['late']['phase'],'matched dv',x['late']['coreW']-x['late']['W'],x['late']['Wenergy']-x['late']['W'])
for k in ('miss','width_ratio','core','balance','loss','damping_margin','phase_coherence','phase_jump','phase_min'):
 print(k,min(x[k] for x in z),max(x[k] for x in z))
print('velocity-only abs point residual median',np.median([abs(x['late']['point_ratio']-x['late']['expected']) for x in z]))
for i,C in d['comparisons'].items():
 ps=C['pairs']
 for ma in [np.inf,.0001,.00005,.00002]:
    for mt in [np.inf,0]:
      q=[p for p in ps if abs(np.diff(p['times'])[0])<=mt and abs(np.diff(p['acceleration'])[0])<=ma]
      if not q:continue
      print(i,ma,mt,len(q),min(p['d_phase'] for p in q),max(p['d_phase'] for p in q))
