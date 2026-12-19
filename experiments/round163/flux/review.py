from run import *
d=evaluate('--partial' in sys.argv)
for key,g in d['groups'].items():
    if key.startswith(('width_','coarse_','fine_','swapped_')):continue
    print(key,g['count'])
    for l in laws:
        for k in signals:
            m=g[l][k]
            print(l,k,*(f"{p} {m[p]['passes']}/{m[p]['count']} {m[p]['median']:.4g} {m[p]['max']:.4g}" for p in models), 'better',m['improved'])
    print('ratios',[(s,m,g['ratio'][s][m]['passes'],g['ratio'][s][m]['max']) for s in signals for m in ('packet','energy')])
for key in ('flux','mirror','interference'):
    z=d['controls'][key]
    print(key,len(z))
    if not z:continue
    if key=='flux':print([max(r[g] for r in z) for g in ('error','energy','blend')])
    if key=='mirror':print(max(r[l] for r in z for l in laws))
    if key=='interference':
        for group in ('primary','fractional'):
            a=[r for r in z if r['group']==group]
            if a:
                for k in signals:
                    print(group,k,max(r[l][k]['average'] for r in a for l in laws),max(r[l][k]['retuned'] or 0. for r in a for l in laws))
print('blanks',d['blank'])
if d['rows']:
    print('checks',max(r['matched'] for r in d['rows']),max(r['data'][l]['err'] for r in d['rows'] for l in laws))
    for l in laws:print(l,d['groups']['all'][l]['checks'])
