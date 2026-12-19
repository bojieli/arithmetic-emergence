from run import *
def checks(data):
    entries={(r['index'],r['law']):r for r in data['rows']}
    out={}
    for law in ['blend','full']:
        summary={}
        if (6,law) not in entries:continue
        p=entries[6,law]
        for i in range(12,20):
            if (i,law) not in entries:continue
            q=entries[i,law]
            if q['group']=='blank':
                summary['blank']={k:maxabs(q['probe'][k]) for k in ['phase','angle','momentum','position']}
                continue
            a={}
            for k in ['phase','overlap','impulse','source_impulse','bend','dx','I','G','clock','force']:
                scale=-1 if q['group']=='mirror' and k in ['impulse','source_impulse','bend','dx','G'] else .25 if q['group']=='half_source' and k not in ('clock','force') else 1.
                a[k]=q['observed'][k]/(scale*p['observed'][k])-1
            a['speed_gap']=q['checks']['speed_error']
            summary[q['group']]=a
        out[law]=summary
    out['assessment']={}
    for n in [2,4,8,16]:
        rows=[r for r in data['rows'] if r['group'] in ('primary','fine') and r['n']==n]
        if not rows:continue
        z={}
        for r in rows:
            c=r['checks']
            a=r['observed']
            z[r['index'],r['law']]=dict(clock=a['clock']/g,force=a['force']/g,ratio=a['matched']/a['clock'],P_omitted=c['omitted'],P_balance=c['balance'],peak=c['peak'],gap=c['speed_error'],phase=abs(a['phase']),momentum=a['impulse'])
        out['assessment'][str(n)]={k:span([r[k] for r in z.values()]) for k in next(iter(z.values()))}
    traces=[]
    for r in data['rows']:
        if r['group']=='blank':continue
        c=schedule()[r['index']];d=Path(f"raw{2*r['index']+int(r['law']=='full')}.txt")
        a=[list(map(float,line.split()[:6])) for line in d.read_text().splitlines()]
        onset=[next((int(q[1]) for q in a if q[j]!=0.),None) for j in [2,3,4,5]]
        origin=min(onset)
        gap=abs(c['bx'])-6*c['sx']
        # Radius 15 sites for a full local update. Each diagnostic has finite additional support.
        strict_ticks=max(0,int((gap*c['n']/.2-20)//30))
        assert origin>=strict_ticks
        A=r['probe']['A']
        t=r['probe'];pred=r['pred']
        mp=minus(pred['micro_phase'],t['angle']);mi=minus(pred['micro_P'],[u/A for u in t['momentum']])
        traces.append(dict(index=r['index'],law=r['law'],group=r['group'],tick=origin,threshold=strict_ticks,phase_trace_error=maxabs(mp)/maxabs(t['angle']),impulse_trace_error=maxabs(mi)*A/maxabs(t['momentum'])))
    out['traces']=traces
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    d=checks(evaluate(True) if partial else json.loads(Path('results.json').read_text()))
    if not partial:Path('audit.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
    for k,v in d['assessment'].items():print(k,v)
    for law in ['blend','full']:
        if law not in d:continue
        for k,r in d[law].items():
            print(law,k,{z:v for z,v in r.items() if z in ['phase','impulse','overlap','momentum']})
