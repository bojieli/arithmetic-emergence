"""Matched-time disjointness and absolute versus normalized contrast checks."""
from pathlib import Path
import math,json
labels=['W','X','Diagonal']
raw=json.load(open('results.json'))
data={(a['axis'],a['stage'],a['case'],a['blank']):a for a in raw['records']}
results=[];counts={}
for (d,ext,k,no),r in data.items():
    if no:continue
    blank=data[d,ext,k,1]
    period=100 if ext else 60
    initial=r['initial'];b0=blank['initial']
    q=dict(axis=d,stage=ext,case=k,radius=r['radius'],phase=r['phase'],shift=r['displacement'],zero=r['zero'],initial=initial,blank_initial=b0,read=r['read'],physical=r['physical'],original_pass=r['passed'],times=[])
    for a,b in zip(r['samples'],blank['samples']):
        assert a['t']==b['t'] and abs(a['x']-b['x'])<1e-12 and abs(a['w']-b['w'])<1e-12
        x,w=a['x']-r['samples'][0]['x'],a['w']-r['samples'][0]['w']
        displacement=math.hypot(math.remainder(x,period),math.remainder(w,period),r['displacement'])
        disjoint=displacement>r['radius']+5 and a['separation']>10
        local=a['tag']*a['moving'];base=b['tag']*b['moving']
        controls=max(a['fixed'],a['mirror'],b['moving'])
        ratio=a['moving']/b['moving']
        standard=a['moving']>=.5 and a['local_gain']>=.25 and a['moving']>2*controls
        readable=min(a['signed'])>.25 and a['pilot']>=.0004
        z=dict(t=a['t'],decision=a['t']>=r['samples'][-3]['t'],disjoint=disjoint,displacement=displacement,
            separation=a['separation'],share=a['moving'],blank_share=b['moving'],share_ratio=ratio,
            whole=a['tag'],blank_whole=b['tag'],local=local,blank_local=base,absolute_ratio=local/base,
            fraction_loss=1-a['moving'],blank_fraction_loss=1-b['moving'],
            local_gain=local/initial,blank_local_gain=base/b0,
            loss_relative_to_initial=1-local/initial,blank_loss_relative_to_initial=1-base/b0,
            absolute_advantage=(local-base)/initial,impossible=b['moving']>=.5,
            stationary=a['fixed'],mirror=a['mirror'],neutral_fraction=a['neutral_share'],
            min_margin=min(a['signed']),read=readable,physical=standard,
            strict=disjoint and standard and readable and local>2*base)
        q['times'].append(z)
    z=q['times'][-3:]
    assert q['original_pass']==all(x['physical'] and x['read'] for x in z)
    q['impossible_count']=sum(x['impossible'] for x in z)
    q['strict_pass']=all(x['strict'] for x in z)
    q['disjoint_count']=sum(x['disjoint'] for x in q['times'])
    q['strict_count']=sum(x['strict'] for x in q['times'])
    results.append(q)
    print(d,ext,k,q['original_pass'],q['strict_pass'],q['strict_count'],q['disjoint_count'],q['impossible_count'],*[round(min(x[v] for x in z),4) for v in ('absolute_ratio','share_ratio','share','min_margin')])
Path('matched.json').write_text(json.dumps(results,indent=1)+'\n')
lines=['# All matched write tests','','All rows show the last three registered times. The ratio columns give the smallest moving-to-blank ratio of local contrast, in absolute units and then after normalizing each by its simultaneous whole-grid value. The strict count counts all time samples with disjoint apertures and write support that pass the added absolute twofold test as well as the other gates.','', '| Axis | End | R | Phase | Shift | Zero backward increment | Initial | Min local | Min local blank | Min absolute ratio | Min share ratio | Min moving share | Min margin | Blank ≥ 1/2 | Physical | Read | Stronger gate | Strict count |','|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|']
for r in results:
    z=r['times'][-3:]
    v=[labels[r['axis']],z[-1]['t'],r['radius'],round(r['phase'],4),r['shift'],r['zero'],round(r['initial'],5)]
    v.extend(f"{min(x[k] for x in z):.5g}" for k in ('local','blank_local','absolute_ratio','share_ratio','share','min_margin'))
    v.extend([r['impossible_count'],r['physical'],r['read'],r['strict_pass'],f"{r['strict_count']}/{r['disjoint_count']}"])
    lines.append('| '+' | '.join(map(str,v))+' |')
Path('matched.md').write_text('\n'.join(lines)+'\n')
