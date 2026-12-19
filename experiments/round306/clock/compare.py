"""Compact all panel outcomes, recording errors and missing launches explicitly."""
from pathlib import Path
import json,sys,statistics
from scorepanel import *
def summarize(q):
    v=[u for u in q if 'ratio'in u]
    return dict(total=len(q),valid=len(v),timing=sum(z['timing']for z in v),joint=sum(z['joint']for z in v),
        usable=sum(z['usable']for z in v),all99=sum(z['accepted']==99 for z in v),
        accepted=sum(z['accepted']for z in v),floor=min((z['floor']for z in v),default=None),
        errors={k:sum(z.get('error')==k for z in q)for k in sorted(set(z['error']for z in q if 'error'in z))})
def generate(q,labels,derivatives=None):
    out={'missing':[n for n,t in labels.items()if t['velocity'] and n not in q['records']]}
    checks=list(q['checks'].values())
    out['checks']={k:max(z.get(k,0.)for z in checks)for k in sorted(set().union(*(set(c)for c in checks)))}
    out['positions']=len(q['records'])*len(data.poses)
    out['correct']=sum(r['selected']==r['target']for rec in q['records'].values()for r in rec.values())
    phase=[t['gain']for w in q['records'].values()for t in w.values()]
    out['gain']=dict(failures=sum('changes'not in g for g in phase),changed=sum(g.get('changes',False)for g in phase),
        deviation=max((g['error']for g in phase if 'changes'in g),default=None))
    out['primary']={}
    out['groups']={}
    for n,z in q['records'].items():
        c=z['origin']['scores']['blind']['center']
        test=dict(v=labels[n]['velocity'],case=c,matched=sum(bool(t['scores']['blind']['matched'].get('usable'))for t in z.values()),
            center=sum(bool(t['scores']['blind']['center'].get('usable'))for t in z.values()))
        if derivatives:
            test['derivatives']=[a.get('joint',a.get('error'))for a in derivatives[n].values()]
        out['primary'][n]=test
        print(n,round(c.get('ratio',0),6),c.get('accepted'),c.get('usable'),test['center'],test['matched'],test.get('derivatives'))
    for mode in ('boost','shift'):
        g=out['groups'][mode]={}
        for k,poses in [('origin',['origin']),('y',['y']),('far',['far']),('total',data.poses)]:
            items=[z[p]['scores']for n,z in q['records'].items()if labels[n]['mode']==mode for p in poses]
            channels=[('blind',x)for x in ('center','matched','same_free','fine_free','coarse_free')]+[(a,'center')for a in ('site','XY','YX','raw')]
            g[k]={channel+'_'+cal:summarize([t[channel][cal]for t in items])for channel,cal in channels}
    return out
def script():
    labels={f'd{d}L{L}':z for (d,L),z in groupings().items()if L!=50}
    labels['blind']=data.cases()
    for name,cases in labels.items():
        if len(sys.argv)>1 and name not in sys.argv:continue
        source=(blind/'results.json')if name=='blind'else (base/(name+'.json'))
        if not source.exists():continue
        derivatives=base/(name+'-derivatives.json')
        x=generate(json.loads(source.read_text()),cases,json.loads(derivatives.read_text())if derivatives.exists()else None)
        (source.parent/(name+'-summary.json')).write_text(json.dumps(x,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':script()
