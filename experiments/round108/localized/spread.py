from spectral import *
import tempfile,subprocess
def inputs():
    yield [K,*[fp(t) for t in U],*lapse.G]
    for c in settings():
        for r in [1,2]:
            j='' if r==1 else '2'
            yield [c['index'],c['m'],r,c['steps'],c['q'+j],c['width'],c['amp'],c['speed' if r==1 else 'v2'],*c['previous'+j],*c['cell'+j]]
def decompose():
    with tempfile.TemporaryDirectory() as tmp:
        fn=tmp+'/spread'
        subprocess.run(['c++','-std=c++17','-O3','spread.cpp','-o',fn],check=True)
        proc=subprocess.run([fn],input=''.join(' '.join(map(str,t))+'\n' for t in inputs()),capture_output=True,text=True,check=True)
    out={}
    names='action energy negative norm density mean initial'.split()
    for line in proc.stdout.splitlines():
        a,b,*v=line.split()
        assert len(v)==14
        full=dict(zip(names,map(float,v[:7])))
        low=dict(zip(names,map(float,v[7:])))
        d=full.copy()
        d['cut']=max(abs(low[k]/full[k]-1) for k in ('action','energy','density','norm'))
        d['negative_fraction']=d['negative']/d['energy']
        d['interference']=d['density']/d['mean']-1
        d['weighted']=d['density']/d['energy']
        d['weight_asymptotic']=d['mean']/d['energy']
        d['frequency']=d['energy']/d['action']
        out[int(a),int(b)]=d
    assert len(out)==36
    return out
def row(c,parts):
    i=c['index']
    trial=score_one(c)
    v=analyze(c)
    raw=[list(map(float,line.split())) for line in Path(f'raw{300+i}.txt').read_text().splitlines()][:-1]
    m=[]
    for r in (1,2):
        j=2+40*(r-1)
        p=parts[i,r].copy()
        H=mean(lapse.G[n%4]*t[j+7] for n,t in enumerate(raw))
        p['density_error']=abs(p['density']/H-1)
        p['initial_error']=abs(p['initial']/raw[0][j+7]-1)
        p['action_error']=abs(p['action']/raw[0][j]-1)
        p['energy_error']=abs(p['energy']/H-1)
        y=v['components'][r-1]
        x=trial['components'][r-1]
        f=p['frequency']/y['coefficients']['omega']
        p['frequency_ratio']=f
        p['broad_error']=abs(f*x['pred']['phase']['gradient']/x['values']['difference']['phase']-1)
        p['uniform_carrier_error']=abs(y['coefficients']['omega']*p['action']/H-1)
        for k in ('phase','momentum'):
            p[k+'_linear_error']=abs(f*y['z'][k+'_lapse'][-1]/y['z'][k+'_source'][-1]-1)
        m.append(p)
    if Path(f'raw{401+i*2}.txt').exists():
        o=__import__('overlap_score').reduce_pair(trial,v)
        for p,x in zip(m,o['components']):
            for k in ('phase','momentum'):
                p[k+'_error']=abs(p['frequency_ratio']*x[k]['lapse'][-1]/x[k]['measured'][-1]-1)
    return dict(case=c,components=m)
def summary(rows):
    d=[e for r in rows for e in r['components']]
    out={}
    for k in d[0]:
        v=[e[k] for e in d if k in e]
        out[k]=dict(n=len(v),range=span(v),median=statistics.median(v),passes1=sum(abs(t)<.01 for t in v),passes5=sum(abs(t)<.05 for t in v))
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    parts=decompose()
    rows=[]
    for c in settings():
        try:rows.append(row(c,parts))
        except FileNotFoundError:
            if not partial:raise
    out=dict(rows=rows,primary=summary(rows[:12]))
    if len(rows)>12:out['controls']=summary(rows[12:])
    if not partial:
        assert len(rows)==18 and out['primary']['phase_error']['n']==24 and out['controls']['phase_error']['n']==12
        Path('spread.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    print('primary maximum errors')
    print({k:v['range'][1] for k,v in out['primary'].items() if 'error' in k or k=='cut'})
    print('energy corrections over all launches',span([d['weighted'] for d in parts.values()]))
