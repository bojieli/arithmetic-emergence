import json
z=json.load(open('results.json'))
for group in ['base','free','closed']:
 d=[x for x in z.values() if x['group']==group and x['k']]
 print(group,len(d),sum(x['moving'] for x in d),sum(x['confined'] for x in d),sum(abs(x['late']['residual'])<.01 for x in d))
 for key in ['rate','speed','core','end','width']:
    print('first-half change',key,max(abs(x['changes'][key]) for x in d))
 for key in ['core','width_ratio','loss','balance','phase_coherence','damping_margin']:
    print(key,min(x[key] for x in d),max(x[key] for x in d))
 if group=='closed':
    for x in d:
        a=z[x['name'].replace('closed','base')]
        print('vs sponge',x['name'],x['core']-a['core'],x['late']['phase_ratio']-a['late']['phase_ratio'],x['late']['W']-a['late']['W'])
