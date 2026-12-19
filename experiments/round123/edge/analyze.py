from overlap_score import *
def component(c,x,y,z,s,ref):
    i=c['index'];r=x['r'];f=x['pred']
    hi=f['high'];bg=1 if c['bx']>0 else -1
    orientation=-1 if hi else 1
    raw=[list(map(float,line.split())) for line in Path(f'raw{300+i}.txt').read_text().splitlines()][:-1]
    j=2+40*(r-1);H=mean(lapse.G[n%4]*t[j+7] for n,t in enumerate(raw))
    A=raw[0][j]
    out=dict(high=hi,r=r,orientation=orientation,energy_ratio=s['energy']/ref['energy'],source_per_energy=H/s['energy'],cut=s['cut'],density_error=abs(s['density']/H-1),action_error=abs(s['action']/A-1),checks=y['checks'],velocity=x['checks']['direct']['speed'],wide_min=x['checks']['direct']['wide_min'],thin_min=x['checks']['direct']['thin_min'],omega=f['omega'],chi=f['chi'],Dx=f['Dx'],I=f['I'],nu=f['nu'],unforced_action_drift=x['checks']['direct']['action'],pred=dict(phase=f['phase']['ray'],bend=f['bend']['cosine_ray'],attraction=f['bend']['gradient'],simple=f['phase']['gradient'],x=f['x']['cosine_ray']))
    for name in ['direct','difference','control']:
        d=x['values'][name]
        obs=dict(phase=d['phase'],bend=d['bend'],x=d['x'],thin=d['thin'],factor=d['phase']/f['phase']['gradient'])
        for key in ['phase','bend','x']:
            obs[key+'_error']=abs(out['pred'][key]/d[key]-1) if d[key] else None
            obs[key+'_tangent']=abs(y['values'][name][key]/d[key]-1) if d[key] else None
        obs['sign']=d['phase']<0 and d['bend']*bg*orientation>0
        out[name]=obs
    a=z['phase'];b=z['momentum']
    out.update(overlap=a['measured'][-1],overlap_ratio=a['measured'][-1]/f['phase']['gradient'],raw_momentum=b['measured'][-1],envelope_momentum=orientation*b['measured'][-1],overlap_error=a['error'],momentum_error=b['error'],overlap_trace=a['trace_error'],momentum_trace=b['trace_error'],momentum_sign=orientation*b['measured'][-1]*bg>0,overlap_min=z['contrast_min'],center_check=z['bend_check'])
    return out
def trial(c,sched):
    d=score_one(c);v=analyze(c);o=reduce_pair(d,v)
    i=c['index']
    out=[component(c,x,y,z,s,t) for x,y,z,s,t in zip(d['components'],v['components'],o['components'],sched['matched'][i],sched['reference'][i])]
    weighted=[scale(z['momentum']['measured'],z['action']*a['orientation']) for z,a in zip(o['components'],out)]
    measured=add(*weighted)
    pred=o['source']['momentum']
    return dict(case=c,components=out,phase_total_error=o['totals']['phase']['error'],momentum_total_error=abs(pred[-1]/measured[-1]-1),momentum_total_trace=ratioerror(pred,measured),phase_total_trace=o['totals']['phase']['trace_error'],actual=measured,expected=pred,phases=o['totals']['phase'])
def summary(rows):
    allx=[x for row in rows for x in row['components']]
    res=dict(n=len(allx))
    for name,sample in [('all',allx),('high',[x for x in allx if x['high']]),('low',[x for x in allx if not x['high']])]:
        if not sample:continue
        a={k:span([x[k] for x in sample]) for k in ('source_per_energy','energy_ratio','density_error','action_error','cut','velocity','wide_min','thin_min','overlap','raw_momentum','envelope_momentum','overlap_error','momentum_error','overlap_min','overlap_ratio','center_check','unforced_action_drift')}
        a['identities']={k:max(x['checks'][k+'_identity'] for x in sample) for k in ['phase','momentum']}
        for tag in ('direct','difference'):
            a[tag]={k:span([e[tag][k] for e in sample]) for k in ('phase','bend','x','factor','phase_error','bend_error','x_error','phase_tangent','bend_tangent')}
            a[tag]['sign']=sum(e[tag]['sign'] for e in sample)
            a[tag]['pass20']=sum(max(e[tag]['phase_error'],e[tag]['bend_error'])<=.2 for e in sample)
        a['momentum_sign']=sum(x['momentum_sign'] for x in sample)
        a['n']=len(sample)
        res[name]=a
    for k in ['phase_total_error','momentum_total_error','phase_total_trace','momentum_total_trace']:
        res[k]=max(row[k] for row in rows)
    return res
if __name__=='__main__':
    partial='--partial' in sys.argv
    schedule=json.loads(Path('schedule.json').read_text())
    rows=[]
    for c in settings():
        try:q=trial(c,schedule)
        except FileNotFoundError:
            if partial:continue
            raise
        rows.append(q)
        print(c['index'],c['pair'],c['group'],*[tuple(round(z,6) for z in [x['direct']['factor'],x['direct']['bend']*1e5,x['envelope_momentum']*1e5,x['direct']['bend_error'],x['momentum_error']]) for x in q['components']])
    out=dict(rows=rows)
    for name in ['primary','controls']:
        group=[r for r in rows if (r['case']['group']=='primary')==(name=='primary')]
        if group:out[name]=summary(group)
    if not partial:
        assert len(rows)==12
        Path("results.json").write_text(json.dumps(out,allow_nan=False,indent=2)+'\n')
