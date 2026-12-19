from run import *
d=evaluate('--partial' in sys.argv)
for g,x in d['groups'].items():
    print(g,x['n'])
    for l in laws:
        for k in signals:
            a=x[l][k]
            print(l,k,*(f"{m} {a[m]['passes']} {a[m]['median']:.4g} {a[m]['max']:.4g}" for m in models))
for g in ('zero','sign','rotation','biased'):
    p=[a for a in d['paired'] if a['group']==g]
    if not p:continue
    print(g,len(p))
    for k in signals:
        for l in laws:
            print(l,k,{t:span([x[l][k][t] for x in p]) for t in p[0][l][k]})
if d['rows']:
    print('energy',max(t['energy_error'] for t in d['rows']))
    print('period',span([t['period'] for t in d['rows']]))
    for l in laws:
        print(l,d['groups']['all'][l]['checks'])
        if 'balanced' in d['groups']:print('balanced',d['groups']['balanced'][l]['checks']['relative_action'])
print(d['blank'])
