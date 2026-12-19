"""Post-design consistency and readout diagnostics for R108."""
from run import *
def controls(rows):
    out={}
    for tag in ('direct','difference'):
        out[tag]={}
        for group in ('mirror','half','weak'):
            pairs=[(r,rows[r['case']['origin']]) for r in rows if r['case']['group']==group]
            stat={}
            for key in ('phase','bend','thin','x'):
                f=.5 if group=='half' else -1 if group=='mirror' and key in ['bend','x'] else 1.
                factors=[x['values'][tag][key]/(f*y['values'][tag][key]) for a,b in pairs for x,y in zip(a['components'],b['components'])]
                if factors:stat[key]=dict(ratio=span(factors),max_abs=max(abs(v-1) for v in factors))
            out[tag][group]=stat
    return out
def diagnostics(rows):
    orig=json.loads(Path('launches.json').read_text())['rows']
    discrepancies={d:[] for d in ['even','odd_peak','speed']}
    for r,s in zip(rows[:12],orig):
        for i,x in enumerate(r['components']):
            for k in ('wide','thin'):
                prev=s[k]['end']['components'][i]
                discrepancies['even'].append(abs(x['even_control'][k][-1]-prev['phase']))
                discrepancies['odd_peak'].append(abs(max(map(abs,x['traces']['control'][k]))-prev['signed_peak']))
            discrepancies['speed'].append(abs(x['checks']['control']['speed']-s['wide']['end']['components'][i]['velocity']))
    out=dict(previous={k:max(v) for k,v in discrepancies.items()})
    entries=[x for r in rows[:12] for x in r['components']]
    out['scale']={}
    for d in sorted(set(r['case']['scale'] for r in rows[:12])):
        group=[r for r in rows[:12] if r['case']['scale']==d]
        agg=aggregate(group)['direct']
        out['scale'][str(d)]={k+'_'+m:agg[k][m]['maximum'] for k in ('phase','bend') for m in (['gradient','proper'] if k=='phase' else ['gradient','cosine'])}
    out['range']={k:span([x['values']['direct'][k] for x in entries]) for k in ['phase','thin','phase_rate','bend','x','w','speed','w_bend']}
    out['thin_wide']=span([x['values']['direct']['thin']/x['values']['direct']['phase'] for x in entries])
    out['speed_pair']=max(abs(r['components'][0]['checks']['direct']['speed']-r['components'][1]['checks']['direct']['speed']) for r in rows[:12])
    out['clock_step']=max(x['checks']['direct'][k+'_step'] for x in entries for k in ('wide','thin'))
    out['integral']=span([x['pred']['I'] for x in entries])
    for k in ('phase','bend'):
        out[k+'_baseline_abs']=max(abs(x['values']['control'][k]) for x in entries)
        out[k+'_baseline_relative_median']=statistics.median(abs(x['values']['control'][k]/x['values']['direct'][k]) for x in entries)
    out['pair_common']={}
    for pair in [('clock','force'),('proper','cosine')]:
        key='_'.join(pair)
        coeff=lambda r:[x['values']['direct'][j+'_coefficient'] for x in r['components'] for j in pair]
        def minimax(c):
            assert min(c)>0
            return (max(c)-min(c))/(max(c)+min(c))
        out['pair_common'][key]=dict(by_case=[minimax(coeff(r)) for r in rows[:12]],global_minimax=minimax([v for r in rows[:12] for v in coeff(r)]))
    return out
def extra(data,var,over):
    rel={}
    for name,start,end in [('primary',0,12),('controls',12,18)]:
        entries=[(x,y,z) for i in range(start,end) for x,y,z in zip(data[i]['components'],var[i]['components'],over[i]['components'])]
        rel[name]=dict(speed_abs_max=max(abs(x['values']['difference']['speed']-y['values']['difference']['speed']) for x,y,z in entries),
            source_per_action_omega=span([over[i]['source']['b'][0]*2/sum(z['action']*y['coefficients']['omega'] for y,z in zip(var[i]['components'],over[i]['components'])) for i in range(start,end)]),
            unfiltered_phase_max=max(over[i]['totals']['unfiltered_phase'] for i in range(start,end)),
            impulse_sign=sum(z['momentum']['measured'][-1]*z['momentum']['predicted'][-1]>0 for x,y,z in entries),
            phase_sign=sum(z['phase']['measured'][-1]*z['phase']['predicted'][-1]>0 for x,y,z in entries))
    return rel
if __name__=='__main__':
    partial='--partial' in sys.argv
    rows=score(True)['rows'] if partial else json.loads(Path('results.json').read_text())['rows']
    result=dict(diagnostics=diagnostics(rows),controls=controls(rows))
    if not partial:
        var,over=[json.loads(Path(f'{p}.json').read_text())['rows'] for p in ('variation','overlap')]
        assert len(rows)==len(var)==len(over)==18
        assert [r['case'] for r in rows]==[r['case'] for r in var]==[r['case'] for r in over]
        result['other']=extra(rows,var,over)
        Path('audit.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(result['diagnostics'])
    for k,v in result['controls']['direct'].items():
        print(k,{x:y['max_abs'] for x,y in v.items()})
    if 'other' in result:print(result['other'])
