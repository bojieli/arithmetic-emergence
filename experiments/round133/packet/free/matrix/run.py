from one import *
def ratio(a,b):
    return a/b if a is not None and b else None
def error(a,b):
    v=ratio(a,b)
    return abs(v-1) if v is not None else None
def product(v):return v[0]*v[1]
def compare(c,controls):
    d={k:read(c,b) for b,k in enumerate(['blend','full'])}
    i=c['index'];s=c['source_beta'];p=c['beta']
    out=dict(index=i,group=c['group'],source=s,probe=p,n=c['n'],single=d)
    if c['group']=='blank':
        out['blank']=dict(phase=max(maxabs(t['probe']['phase']) for t in d.values()),impulse=max(maxabs(t['probe']['momentum']) for t in d.values()))
        return out
    m=[v['checks'] for v in d.values()]
    ok=all(min(q['minimum'],q['source_min'])>.1 and q['peak']<.1 and max(q['source_speed'],q['speed_error'])<=.001 and q['peak_phase']<.2 for q in m)
    a,b=[t['observed'] for t in d.values()]
    q={k:ratio(a[k],b[k]) for k in ['phase','overlap','impulse','I','G']}
    q['probe_factor']=ratio(q['impulse'],q['G'])
    if s==0 and p==0:controls[c['group']]=q
    calibration=controls[c['group']]
    z=[1-p*p,1-s*s]
    preds={}
    for name in ['impulse','phase','overlap']:
        scale=calibration[name]
        models=dict(limit=product(z),plane=product(c['plane']),packet=product(c['eta']),calibrated=scale*product(z),
            source_only=scale*z[1],probe_only=scale*z[0],constant=scale)
        preds[name]={k:dict(predicted=v,error=error(v,q[name]),sign=(q[name] is not None and v*q[name]>0)) for k,v in models.items()}
    diagnostics={}
    for k,j in [('G',1),('I',1),('probe_factor',0)]:
        diagnostics[k]=dict(measured=q[k],eta_error=error(c['eta'][j],q[k]),direct_limit_error=error(z[j],q[k]),calibrated_error=error(calibration[k]*z[j],q[k]))
    out.update(valid=ok,measured=q,forecasts=preds,diagnostics=diagnostics)
    return out
def stats(a,threshold=.1):
    vals=[x for x in a if x is not None]
    if not vals:return dict(n=len(a),valid=0)
    return dict(n=len(a),valid=len(vals),median=median(vals),max=max(vals),worst=a.index(max(vals)),passes=sum(x<=threshold for x in vals))
def summarize(rows):
    out=dict(n=len(rows),valid=sum(t['valid'] for t in rows))
    for key in ['phase','overlap','impulse']:
        out[key]={m:stats([r['forecasts'][key][m]['error'] if r['valid'] else None for r in rows]) for m in rows[0]['forecasts'][key]}
        out[key]['sign']=sum(r['forecasts'][key]['limit']['sign'] for r in rows)
    out['diagnostics']={k:{p:stats([r['diagnostics'][k][p] for r in rows]) for p in ('eta_error','direct_limit_error','calibrated_error')} for k in ('G','I','probe_factor')}
    for law in ('blend','full'):
        out[law]={k:stats([r['single'][law]['errors'][k] for r in rows],.01 if k.startswith('micro_') else .2) for k in ('micro_phase_overlap','micro_P_impulse','mono_phase_overlap','mono_P_impulse','mono_phase_phase')}
        out[law]['checks']={k:span([r['single'][law]['checks'][k] for r in rows]) for k in ('source_min','minimum','peak','speed_error','source_speed','peak_phase','balance')}
    return out
def evaluate(partial=False):
    verify();rows=[];controls={}
    for c in schedule():
        try:r=compare(c,controls)
        except FileNotFoundError:
            if partial:continue
            raise
        rows.append(r)
    data=dict(rows=rows,calibration=controls)
    moving=[r for r in rows if r['group']!='blank' and (r['source'] or r['probe'])]
    primary=[r for r in moving if r['group']=='grid']
    sets=dict(primary=primary,both=[r for r in primary if r['source'] and r['probe']],opposite=[r for r in primary if r['source']*r['probe']<0])
    for k in ['swapped','fine']:sets[k]=[r for r in moving if r['group']==k]
    for k,v in sets.items():
        if v:data[k]=summarize(v)
    direction=[]
    for r in primary:
        for t in primary:
            if r['index']>=t['index']:continue
            if (r['source']==t['source'] and r['probe']==-t['probe']) or (r['probe']==t['probe'] and r['source']==-t['source']):
                direction.append(dict(ids=[r['index'],t['index']],**{k:error(r['measured'][k],t['measured'][k]) for k in ['phase','impulse','overlap']}))
    data['direction']=direction
    return data
if __name__=='__main__':
    partial='--partial' in sys.argv
    data=evaluate(partial)
    for r in data['rows']:
        if r['group']=='blank':continue
        q=r['forecasts']['impulse']
        print(r['index'],r['source'],r['probe'],r['valid'],*[f'{v:.6g}' if v!=None else '-' for v in [r['measured']['impulse'],q['limit']['error'],q['packet']['error'],q['calibrated']['error']]])
    if not partial:
        assert len(data['rows'])==37
        Path('results.json').write_text(json.dumps(data,allow_nan=False,indent=2)+'\n')
