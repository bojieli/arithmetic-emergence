from run import *
d=evaluate('--partial' in sys.argv)
for g,x in d['groups'].items():
    print(g,x['n'])
    for l in laws:
        for k in signals:
            a=x[l][k]
            print(l,k,*(f"{m} {a[m]['passes']} {a[m]['median']:.4g} {a[m]['max']:.4g}" for m in models))
for kind,g in d['direction'].items():
    for l in laws:
        for k in signals:
            x=g[l][k]
            print(kind,l,k,x['ratio'],x['contrast'],*[(m,x[m]['passes'],x[m]['max']) for m in ('reversal','contrast_error','unchanged','plane')])
if d['rows']:
    print('speed',max(r['data'][l]['trajectory']['speed_error'] for r in d['rows']+d['blank'] for l in laws))
    print('energy',max(r['energy_error'] for r in d['rows']))
    for l in laws:
        print(l,d['groups']['all'][l]['checks'])
        print(d['rows'][0]['data'][l]['repeat'])
print(d['blank'])
