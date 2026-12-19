from analyze import *
def summarize_branch(rows,ref,branch):
    samples=[(r,x) for r in rows if r['case']['group']=='primary' for x in r['components'] if x['high']==branch]
    if not samples:return {}
    out={}
    def get(k,f):
        out[k]=span([f(r,x,ref[r['case']['baseline']]['components'][x['r']-1]) for r,x in samples])
    get('transfer_bend_ratio',lambda r,x,q:x['direct']['bend']/q['direct']['bend'])
    get('source_ratio',lambda r,x,q:x['source_per_energy']/(q['source']/q['energy']))
    get('angle_ratio',lambda r,x,q:x['direct']['phase']/q['direct']['phase'])
    get('momentum_ratio',lambda r,x,q:x['envelope_momentum']/q['momentum'])
    get('coupling_baseline_phase_fraction',lambda r,x,q:abs(x['control']['phase']/x['direct']['phase']))
    get('coupling_baseline_bend_fraction',lambda r,x,q:abs(x['control']['bend']/x['direct']['bend']))
    get('factor_minus_mono',lambda r,x,q:x['direct']['factor']+x['chi']/(.001*x['omega']))
    get('matched_minus_mono',lambda r,x,q:x['overlap_ratio']+x['chi']/(.001*x['omega']))
    get('band_factor',lambda r,x,q:-x['chi']/(.001*x['omega']))
    return out
def histories(r):
    c=r['case'];full=score_one(c);u=[]
    for x,z in zip(full['components'],r['components']):
        series=x['traces']['direct'];even=x['even_direct']
        factor=1 if c['bx']>0 else -1
        signs=[]
        for s in (1,-1):
            def response(k):return add(even[k],scale(series[k],s))
            test=response('wide');a=bend(response('x'))
            signs.append(dict(drive=s,phase=test[-1],bend=a,passes=test[-1]*s<0 and a*z['orientation']*s*factor>0))
        unforced=read(triplets(c)[0][0])[z['r']-1]
        plus=read(triplets(c)[0][1])[z['r']-1]
        minus=read(triplets(c)[0][2])[z['r']-1]
        floor=min(abs(t/u[k][0]) for k in ['wide','thin'] for u in [plus,minus,unforced] for t in u[k])
        peak=max(abs(cmath.phase(t/p)) for k in ['wide','thin'] for u in [plus,minus] for t,p in zip(u[k],unforced[k]))
        ctr=max(abs(t) for t in unforced['x'])
        u.append(dict(r=z['r'],high=z['high'],phase=series['wide'],x=series['x'],single=signs,floor=floor,peak=peak,unforced_offset=ctr))
    return dict(index=c['index'],components=u)
def summary_check(rows):
    data=json.loads(Path('schedule.json').read_text())
    ll={q['index']:q for q in json.loads(Path('reference.json').read_text())['rows']}
    for c,t in zip(data['cases'],data['reference']):
        assert max(abs(z['energy']/q['energy']-1) for z,q in zip(t,ll[c['baseline']]['components']))<1e-11
    ids={r['case']['index']:r for r in rows}
    ctrls={}
    for i in [9,10,11]:
        if i not in ids:continue
        a,b=ids[i],ids[0];group=a['case']['group'];ctrls[group]={}
        for k in ['phase','bend','x']:
            t=-1 if group=='mirror' and k!='phase' else .5 if group=='half' else 1
            ratios=[x['direct'][k]/(t*y['direct'][k]) for x,y in zip(a['components'],b['components'])]
            ctrls[group][k]=span(ratios)
    hh_ll=[]
    for i in [0,3,6]:
        if i not in ids:continue
        a=ids[i];q=ll[a['case']['baseline']]
        for x,y,s in zip(a['components'],q['components'],data['matched'][i]):
            hh_ll.append(dict(index=i,r=x['r'],relative_energy=s['energy']/y['energy']-1,source_ratio=x['source_per_energy']*y['energy']/y['source'],bend_ratio=x['direct']['bend']/y['direct']['bend']))
    trace=[histories(r) for r in rows]
    entries=[e for g in trace for e in g['components']]
    return dict(upper=summarize_branch(rows,ll,True),lower=summarize_branch(rows,ll,False),controls=ctrls,partners=hh_ll,histories=trace,signs=sum(s['passes'] for e in entries for s in e['single']),n=len(entries)*2,peak=max(e['peak'] for e in entries),floor=min(e['floor'] for e in entries),offset=max(e['unforced_offset'] for e in entries))
if __name__=='__main__':
    partial='--partial' in sys.argv
    if partial:
        schedule=json.loads(Path('schedule.json').read_text())
        rows=[trial(c,schedule) for c in settings() if Path(f"raw{401+2*c['index']}.txt").exists()]
    else:
        rows=json.loads(Path('results.json').read_text())['rows']
    out=summary_check(rows)
    print({k:v for k,v in out.items() if k not in ('histories','partners')})
    if not partial:
        Path('check.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
