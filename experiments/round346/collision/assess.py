from pathlib import Path
import json,sys
def load(path):return json.loads(path.read_text())
def span(vals):
    x=[t for t in vals if t is not None]
    return [min(x),max(x)]if x else []
def assess(study):
    f=Path(study)
    a=load(f/'results.json');b=load(f/'pairs.json')
    pooled={}
    base=study=='coast'
    selection={n:t for n,t in a.items()if 'g0a'not in n and 'a0p' not in n}
    if base:
        interp=load(f/'interpolation.json')
        check={n:row for n,row in interp.items() if row['eligible']}
        print('rerun 6/10-point fully eligible pairs',len(check))
        for channel in ('primary','projection'):
            for version in [2,6,10]:
                z=[v['pairs'][str(version)][channel]for v in check.values()]
                print(channel,version,'even ratios',span(r['ratio']for r in z),'pass',sum(r['endpoint']for r in z))
            y=[z['bias'][channel] for v in check.values()for z in v['shots'].values()]
            print('linear bias range',span(abs(z['observed'])for z in y),'prediction residual',span(abs(z['observed']-z['prediction'])for z in y),'high-order residual',span(abs(z['high_order'])for z in y))
    for chan in (['only']if base else ['tile','point']):
        chosen={n:(r if base else r[chan])for n,r in selection.items()}
        for grid in ['all']+sorted(set(n.split('g')[0]for n in chosen)):
            rows={k:v for k,v in chosen.items()if grid=='all'or k.startswith(grid+'g')}
            z={k:v for k,v in rows.items()if 'error'not in v}
            keep={k:v for k,v in z.items()if all(v[q]for q in ('prepared','resolved','steady','isolated'))and (base or v['strict'])}
            keys=('prepared','resolved','steady','isolated')if base else ('prepared','resolved','steady','isolated','strict')
            details={k:sum(y[k]for y in z.values())for k in keys}
            details.update(count=len(rows),valid=len(z),eligible=len(keep),passes=sum(y['passed' if base else 'success']for y in z.values()))
            stats=pooled.setdefault(chan,{})[grid]=dict(screen=details)
            for metric in ('mean','low','overlap','peak','charge','drift','contamination','expected'):
                stats[metric]=span(abs(y[metric])for y in keep.values())
            print(chan,grid,details)
            for key in ('primary','projection'):
                ratios=[abs(y[key]['ratio']-1)for y in keep.values()]
                d={v:sum(y[key][v]for y in keep.values())for v in ('accepted','endpoint')}
                d.update(ratio=span(y[key]['ratio']for y in keep.values()),closest=min(ratios)if ratios else None)
                stats[key]=d
            if grid=='all':
                for key in ('primary','projection'):
                    print(key,stats[key])
                print('Eligible ranges',[(k,stats[k])for k in ('mean','overlap','low','contamination','expected')])
                print('max charge',max(t['charge']for t in z.values()))
                for key in ('primary','projection'):
                    pairs=[(t if base else t[chan])[key]for n,t in b.items()if n in keep and n[:-2]+'n'+n[-1]in keep]
                    print(key,'eligible pairs',len(pairs),span(t['ratio']for t in pairs),sum(t['endpoint']for t in pairs))
    (f/'assessment.json').write_text(json.dumps(pooled,allow_nan=False,indent=1)+'\n')
if __name__=='__main__':assess(sys.argv[1])
