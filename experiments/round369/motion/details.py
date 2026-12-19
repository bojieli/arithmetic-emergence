from run import *
v=json.load(open('results.json'))
for group in ['base','wide','free','empty','disp','half','double']:
 rows=[x for x in v.values() if x['group']==group and x['k']!=0]
 print(group,'moving',sum(x['moving'] for x in rows),'confined',sum(x['confined'] for x in rows),'ratio pass',sum(x['late']['ratio_pass'] for x in rows),'n',len(rows))
 for key in ['core','width_ratio','loss','balance','damping_margin','max_transverse','phase_coherence','phase_min']:
    print(key, min(x[key] for x in rows),max(x[key] for x in rows))
 for name,fun in [('phase',lambda x:x['late']['phase_ratio']),('resid',lambda x:x['late']['residual']),('point',lambda x:x['late']['point_ratio']-x['late']['phase_ratio']),('demod',lambda x:x['late']['demod_ratio']-x['late']['phase_ratio']),('speed_core',lambda x:x['late']['coreW']-x['late']['W']),('speed_energy',lambda x:x['late']['Wenergy']-x['late']['W'])]:
    print(name,min(map(fun,rows)),max(map(fun,rows)))
 if group!='base':
    for name,fun in [('speed',lambda x:x['late']['W']),('rate',lambda x:x['late']['phase_ratio']),('width',lambda x:x['width_ratio']),('core',lambda x:x['core'])]:
        print('change',name,max(abs(fun(x)-fun(v[x['name'].replace(group,'base')])) for x in rows))
for R in (16,20):
 a=v[f'base_{R}_10'];b=v[f'base_{R}_-10'];print('mirror',R,a['end']+b['end'],a['late']['W']+b['late']['W'],a['late']['phase_ratio']-b['late']['phase_ratio'])
