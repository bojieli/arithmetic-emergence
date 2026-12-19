import json,math
from pathlib import Path
from run import names
a=json.load(open('results.json'));b=json.load(open('filter.json'));dirs=['W','X','Diagonal']
label=['pilot','center','global','blind','average_known','average_none','average_midpoint']
out={};lines=['# Tick-by-tick reader comparison','','All counts refer to one pair of opposite inputs at the same time. One wrong member counts as a failure. Early includes ticks 0–600 and late includes 480–600. The pilot column reports sign only, and the weak column also applies the projection margin. The last three readers average over up to 26 preceding and current ticks. Joint counts refer exclusively to the prespecified matched pilot and physical test.','','| Axis | R | Phase | Window | Field | Pilot | Center | Global | Blind | Avg known | Avg none | Avg midpoint | Weak | Joint passed |','|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|']
for z in a['runs']:
    for key in ('all','late'):
        raw=z[key]
        for no,kind in enumerate(('wave','blank')):
            f=next(q for q in b if q['axis']==z['axis'] and q['case']==z['case'] and q['blank']==no)
            r=[raw[kind][name] for name in names]+[f[k][key] for k in ('known','none','midpoint')]
            errors=[x['pair']['count'] for x in r]
            row=out.setdefault((int(z['radius']),key,kind),dict(errors=dict.fromkeys(label,0),ticks=0,longest=dict.fromkeys(label,0),flips=dict.fromkeys(label,0),coherence={k:[1.,0.] for k in label},eligible=0,physical_misses=0,joint_misses=0,weak=0))
            row['ticks']+=raw['ticks']
            for name,x in zip(label,r):
                row['errors'][name]+=x['pair']['count']
                row['longest'][name]=max(row['longest'][name],x['pair']['longest'])
                row['flips'][name]+=sum(y['flips'] for y in x['signs'])
                row['coherence'][name]=[fn(row['coherence'][name][i],*[y['coherence'] for y in x['signs']]) for i,fn in enumerate((min,max))]
            if not no:
                row['eligible']+=raw['eligible'];row['physical_misses']+=raw['physical_fail']['count']
                row['joint_misses']+=raw['joint_fail']['count'];row['weak']+=raw['weak']['count']
            vals=[dirs[z['axis']],int(z['radius']),'π/4' if z['phase'] else '0',key,kind,*errors,raw['weak']['count'] if not no else '–',f"{raw['eligible']-raw['joint_fail']['count']}/{raw['eligible']}" if not no else '–']
            lines.append('| '+' | '.join(map(str,vals))+' |')
for key,q in out.items():
    if key[-1]=='blank':
        for field in ['eligible','physical_misses','joint_misses','weak']:q[field]=None
for key,q in out.items():print(key,q['ticks'],list(q['errors'].values()),q['weak'],q['eligible'],q['joint_misses'])
Path('totals.json').write_text(json.dumps({'_'.join(map(str,k)):v for k,v in out.items()},indent=1)+'\n')
Path('counts.md').write_text('\n'.join(lines).replace('Early includes','All includes')+'\n')
