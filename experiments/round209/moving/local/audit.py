import json,sys
from pathlib import Path
def load(name):
    return json.loads(Path(name+'.json').read_text())
def span(v):
    a=[x for x in v if x is not None]
    if a:return [min(a),max(a)]
def summarize(label):
    direct=label!='free'
    q=load('direct' if label=='direct' else 'finedirect'if direct else 'finebox')
    arr=[q[n] for n in q]
    out={}
    if direct:
        out['verification']=dict(n=len(arr),free_sphere=span(z['check'].get('sphere')for z in arr),
         signal=span(max(z['check']['signal'].values()) for z in arr if not z['config']['gamma']or label=='direct'),
         action=span(z['check']['action']for z in arr if not z['config']['gamma']or label=='direct'),
         axis=span(z['check']['axis']for z in arr),origin=span(z['check']['origin']for z in arr))
    phase=load('phase'+('finedirect' if label=='active' else label))['trajectories']
    path=load('paths'+label)['scores']
    variation=load('variation'+label)
    registration=load('certificate'+label)
    route=load('causal'+label)['cases']
    derivative=load('covector'+label)
    for mode in ('boost','shift'):
        names=[n for n in q if mode in n]
        groups=out[mode]={}
        for g in (0.,.032):
            used=[n for n in names if q[n]['config']['gamma']==g]
            if not used:continue
            a=groups[g]=dict(n=len(used))
            for key in ('complex_linear','complex_cubic','charge','peak_linear'):
                z=[q[n]['report'][key].get('stats',{})for n in used]
                a[key]=dict(valid=sum('ratio'in x for x in z),passed=sum(bool(x.get('passes'))for x in z),
                     better=sum(x['proper']['rms']<x['leading']['rms']for x in z if x.get('proper')),
                     **{k:span(x.get(k)for x in z)for k in ('ratio','floor','accepted','positive')})
            z=[phase[n]for n in used]
            a['phase']=dict(gain=max(x.get('maximum_difference',0.)for x in z),raw=span(x.get('original_success')for x in z),
                 blind=span(x['blind']['ratio']for x in z if x.get('blind')),accepted=span(x['blind']['accepted']for x in z if x.get('blind')))
            for k in ('straight','fit'):
                a[k]=span(derivative[n].get(k,{}).get('canonical',{}).get('all')for n in used)
            a['fitted']=span(variation[n]['adversary'].get('modified',{}).get('accepted')for n in used)
            a['branches']=span(len(registration[n][j].get('candidates',[]))for n in used for j in range(3))
            a['radius']=span(registration[n][j]['certificate'].get('at_least')for n in used for j in range(3))
            a['route']=[]
            for j in range(2):
                w=[route[n][j]for n in used]
                a['route'].append(dict(passes=sum(bool(x.get('timing'))for x in w),ratio=span(x.get('ratio')for x in w),
                   errors=[x['error']for x in w if 'error'in x],accepted=span(x.get('accepted')for x in w),
                   floor=span(path[n].get('wire'+str(j),{}).get('minimum')for n in used)))
            print(label,mode,g,a['complex_linear'],a['phase'],a['straight'],a['route'])
    return out
if __name__=='__main__':
    z={label:summarize(label)for label in sys.argv[1:]}
    Path('audit.json').write_text(json.dumps(z,indent=1,allow_nan=False)+'\n')
