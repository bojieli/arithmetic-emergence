from one import *
laws=['blend','full']
signals=['impulse','overlap']
models=['micro','energy','bond','charge','point']
def rel(x,y):return abs(x/y-1) if y else None
def stats(rows,threshold=.1):
    v=[y for y in rows if y is not None and isfinite(y)]
    if not v:return dict(count=len(rows),passes=0)
    return dict(count=len(rows),passes=sum(y<=threshold for y in v),max=max(v),median=median(v),worst=rows.index(max(v)))
def pair(c,b):
    d=read(c,b);a=d['probe']['A'];ch=d['checks'];obs=d['observed'];init=c['initial']
    z=[list(map(float,t.split())) for t in Path('raw%d.txt'%(2*c['index']+b)).read_text().splitlines()]
    assert all(len(r)==(61 if j%(4*c['n'])==0 else 10) and all(map(isfinite,r)) for j,r in enumerate(z))
    calc=dict(zip(['P','norm','blend','full','prev_norm'],z[0][-5:]))
    calc['action']=d['source'].get('A',0)
    if c['group']=='blank':
        return dict(peak=ch['peak'],phase=maxabs(d['probe']['phase']),matched=maxabs(d['probe']['angle']),impulse=maxabs(d['probe']['momentum'])/a)
    error=max([rel(calc[k],init[k]) for k in ['norm','blend','full','action']]+[abs(calc['P']-init['P'])/init['action']])
    data=dict(checks=ch,initial=calc,err=error,source_speed=d['source']['velocity'],obs={k:obs[k] for k in signals})
    def aux(i,sign):return sign*sum(r[i] for r in z[:-1])*.2/c['n']/a
    data.update(aux=dict(impulse=aux(9,1),overlap=aux(8,-1)),micro=dict(impulse=d['pred']['micro_P'][-1],overlap=d['pred']['micro_phase'][-1]))
    return data
def row(c,refs):
    d={k:pair(c,b) for b,k in enumerate(laws)}
    r={k:c[k] for k in ('index','n','model','group','q','current','sw','bw','swapped','initial','negative','eta','error')}
    r['data']=d
    if c['group']=='blank':return r
    key=c['n'],c['swapped']
    if c['group']=='rest':refs[key]=r
    ref=refs[key];x=c['initial'];w=ref['initial']
    r['matched']=rel(x[c['model']],w[c['model']]) if c['model'] in ('energy','blend') else 0
    r['ratios']={}
    for k in signals:
        ratio=d['blend']['obs'][k]/d['full']['obs'][k]
        ratio0=ref['data']['blend']['obs'][k]/ref['data']['full']['obs'][k]
        r['ratios'][k]=dict(ratio=ratio,energy=rel(ratio0,ratio),packet=rel(c['eta'],ratio))
    for l in laws:
        m=d[l];h=ref['data'][l];m['results']={}
        for k in signals:
            y=h['obs'][k];u=m['obs'][k]
            basis=y*(m['aux'][k]/h['aux'][k])*(w['norm']/x['norm'])
            preds=dict(micro=m['micro'][k],point=y*x['energy']/w['energy'],energy=basis*x['energy']/w['energy'],bond=basis*x[l]/w[l],charge=basis*x['action']/w['action'])
            m['results'][k]={a:dict(value=v,error=rel(v,u),same=v*u>0) for a,v in preds.items()}
    return r
def summarize(rows):
    if not rows:return {}
    out=dict(count=len(rows))
    for l in laws:
        out[l]={}
        z=[r['data'][l] for r in rows]
        for k in signals:
            a=[r['results'][k] for r in z]
            g={m:stats([t[m]['error'] for t in a],.01 if m=='micro' else .1) for m in models}
            for m in models:
                g[m]['sign']=sum(t[m]['same'] for t in a)
                g[m]['worst_id']=rows[g[m]['worst']]['index']
            g['improved']=sum(t['bond']['error']<t['energy']['error'] for t in a)
            out[l][k]=g
        out[l]['checks']={k:span([r['checks'][k] for r in z]) for k in ['minimum','peak','action','source_action','balance']}
    out['ratio']={k:{m:stats([r['ratios'][k][m] for r in rows]) for m in ('energy','packet')} for k in signals}
    return out
def controls(rows,refs):
    pairs={};flux=[];mirror=[];interference=[]
    for r in rows:
        k=(r['n'],r['swapped'],r['model'],r['sw'],r['bw'],r['q'],r['current'])
        pairs[k]=r
    for k,r in pairs.items():
        n,s,m,width,ofs,q,j=k
        if not q:continue
        ref=refs[n,s]
        plus=pairs.get((*k[:-1],1));minus=pairs.get((*k[:-1],-1));balanced=pairs.get((*k[:-1],0))
        if plus:
            flux.append(dict(index=r['index'],j=j,error=max(abs(r['data'][l]['initial']['P']/plus['data'][l]['initial']['P']-j) for l in laws),
                energy=rel(r['initial']['energy'],plus['initial']['energy']),blend=rel(r['initial']['blend'],plus['initial']['blend'])))
        if j==1:
            t=pairs.get((n,s,m,width,-ofs,q,-1))
            if t:
                mirror.append(dict(index=r['index'],other=t['index'],**{l:abs((r['data'][l]['obs']['impulse']-t['data'][l]['obs']['impulse'])/ref['data'][l]['obs']['impulse']) for l in laws}))
        if abs(j)<1 and plus and minus and balanced:
            record=dict(index=r['index'],current=j,group=r['group'],q=q,offset=ofs,model=m)
            for l in laws:
                record[l]={}
                for obs in signals:
                    p,a,b,y=[u['data'][l]['obs'][obs] for u in (plus,minus,balanced,r)]
                    z=.5*((1+j)*p+(1-j)*a)
                    cross=b-.5*(p+a)
                    record[l][obs]=dict(average=rel(z,y),cross=cross/y,retuned=(rel(z+sqrt(1-j*j)*cross,y) if j else None),direction=(p-a)/(.5*(p+a)))
            interference.append(record)
    return dict(flux=flux,mirror=mirror,interference=interference)
def evaluate(partial=False):
    verify();refs={};rows=[];blank=[]
    for c in schedule():
        if partial and not all(Path(f"raw{c['index']*2+b}.txt").exists() for b in [0,1]):continue
        t=row(c,refs)
        (blank if t['group']=='blank' else rows).append(t)
    out=dict(rows=rows,blank=blank,groups={},controls=controls(rows,refs))
    for label in ['rest','offset','primary','fractional','width','swapped','coarse','fine','all']:
        z=[t for t in rows if label=='all' or t['group']==label]
        if not z:continue
        out['groups'][label]=summarize(z)
        if label in ('primary','width','swapped','coarse','fine'):
            for model in ('energy','blend'):
                u=[t for t in z if t['model']==model]
                if u:out['groups'][label+'_'+model]=summarize(u)
                if u and label=='primary':
                    for at in ('center','side'):
                        h=[t for t in u if (not t['bw'])==(at=='center')]
                        if h:out['groups'][model+'_'+at]=summarize(h)
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    out=evaluate(partial)
    for r in out['rows']:
        print(r['index'],r['group'],r['model'],r['q'],r['current'],r['bw'],*[format(y,'.5g') for l in laws for y in [r['data'][l]['obs']['impulse'],*[r['data'][l]['results']['impulse'][model]['error'] for model in ('energy','bond','micro')]]])
    if not partial:
        assert len(out['rows'])==128 and len(out['blank'])==1
        Path('results.json').write_text(json.dumps(out,allow_nan=False,indent=2)+'\n')
