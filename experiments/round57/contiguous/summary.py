import json
from pathlib import Path
out=json.load(open('results.json'));dirs=['W','X','Diagonal']
rows=[]
for obj in out['runs']:
    for name in ('all','late'):
        q=obj[name]
        for kind in ('wave','blank'):
            w=q[kind]
            a,b=w['signs']
            rows.append(dict(d=dirs[obj['axis']],case=obj['case'],window=name,background=kind,
                samples=q['samples'],wrong=w['pair_wrong']['count'],wrong_run=w['pair_wrong']['longest'],weak=w['pair_weak']['count'],
                weak_run=w['pair_weak']['longest'],flips=[a['flips'],b['flips']],coherence=min(a['coherence'],b['coherence']),minimum=min(a['minimum'],b['minimum']),
                eligible=q['eligible'],passed=q['eligible']-q['joint_fail']['count'],longest_joint=q['joint_fail']['longest'],
                phys_failed=q['physical_fail']['count'],abs_failed=q['strict_fail']['count']))
summary={}
for key in ('all','late'):
    for kind in ('wave','blank'):
        x=[a for a in rows if a['window']==key and a['background']==kind]
        r={k:sum(a[k] for a in x) for k in ('wrong','weak','samples')}
        r['flip_count']=sum(sum(a['flips']) for a in x)
        r['coherence_range']=[min(a['coherence'] for a in x),max(a['coherence'] for a in x)]
        r['weak_longest']=max(a['weak_run'] for a in x)
        r['min_margin']=min(a['minimum'] for a in x)
        if kind=='wave':
            r.update({k:sum(a[k] for a in x) for k in ('eligible','passed','phys_failed','abs_failed')})
            r['joint_longest']=max(a['longest_joint'] for a in x)
        summary[key+'_'+kind]=r
print(summary)
Path('summary.json').write_text(json.dumps(summary,indent=2)+'\n')
lines=['# Dense readout checks','','The all window covers +0 to +120 and late covers +96 to +120. Wrong and weak counts score the two signs together. Flips count sign transitions separately for the two inputs. Coherence and minimum signed projection report the less favorable sign. Joint passes include physical concentration, blank comparison and both signs whenever all apertures are separated.','', '| Axis | Case | Window | Field | Wrong | Longest wrong | Weak | Longest weak | Flips (+,−) | Coherence | Minimum | Joint passes | Longest joint failure |','|---|---:|---|---|---:|---:|---:|---:|---|---:|---:|---|---:|']
for a in rows:
    vals=[a[k] for k in ('d','case','window','background','wrong','wrong_run','weak','weak_run')]+[str(tuple(a['flips'])),round(a['coherence'],6),round(a['minimum'],6)]
    vals+=[str(a['passed'])+'/'+str(a['eligible']),a['longest_joint']] if a['background']=='wave' else ['–','–']
    lines.append('| '+' | '.join(map(str,vals))+' |')
Path('summary.md').write_text('\n'.join(lines)+'\n')
