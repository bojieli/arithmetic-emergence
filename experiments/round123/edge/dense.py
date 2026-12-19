from analyze import *
def analyze_one(d,r):
    i=d['i']+500
    rows=[list(map(float,s.split())) for s in Path(f'raw{i}.txt').read_text().splitlines()]
    assert len(rows)==d['steps']+1 and all(len(q)==42 and q[0]==i and q[1]==j and all(map(isfinite,q)) for j,q in enumerate(rows))
    k=2+20*(r-1);x=list(zip(*(a[k:k+20] for a in rows)))
    def complex_series(j):
        return [complex(a,b) for a,b in zip(x[j],x[j+1])]
    def center(j):return [cmath.phase(z)*.2*d['m']/tau for z in complex_series(j)]
    w=complex_series(8);a=phase(w);sample=phase(w[::8])
    winding=[round((u-v-y+x)/tau) for u,v,y,x in zip(a[8::8],a[::8],sample[1:],sample)]
    c=coefficients(r,0.,d)
    original=read(d)[r-1]
    return dict(wide=w,phase=a,action=center(1),power=center(6),omega=c['omega'],omega_read=8*slope(a),winding=span(winding),expected=int(c['high']),max_tick=max(abs(a-b) for a,b in zip(a,a[1:])),minimum=min(abs(t/w[0]) for t in w),shared_signal=max(abs(z/u-1) for z,u in zip(w[::8],original['wide'])),shared_action=max(map(abs,dif(center(1)[::8],original['x']))))
def trio(c,r,b):
    q,p,m=[analyze_one(d,r) for d in triplets(c)[b]]
    result={k:q[k] for k in ('omega','omega_read','expected','winding')}
    result['rate_error']=abs(q['omega_read']/q['omega']-1)
    result['winding_pass']=all(y['winding']==[q['expected']]*2 for y in [q,p,m])
    result['max_tick']=max(y['max_tick'] for y in [q,p,m])
    result['minimum']=min(y['minimum'] for y in [q,p,m])
    for key in ('shared_signal','shared_action'):result[key]=max(y[key] for y in [p,m,q])
    result['phase_error']=max(abs(a-az+cmath.phase(u/v)) for z in [p,m] for a,az,u,v in zip(z['phase'],q['phase'],z['wide'],q['wide']))
    result['odd']={}
    for k in ['power','action']:
        tr=odd(p[k],m[k])
        result['odd'][k]=8*bend(tr)
        result['odd'][k+'_eight']=bend(tr[::8])
    return result
def collect_result(c,r,partial):
    a=trio(c,r,0)
    z=dict(index=c['index'],r=r,high=bool(a['expected']),direct=a,values=dict(direct=a['odd']))
    try:b=trio(c,r,1)
    except FileNotFoundError:
        if partial:return z
        raise
    z['zero']=b
    z['values']['difference']={k:a['odd'][k]-b['odd'][k] for k in a['odd']}
    return z
def totals(rows):
    out={}
    for tag in ['direct','difference']:
        pairs=[(r['values'][tag],-1 if r['high'] else 1) for r in rows if tag in r['values']]
        if pairs:out[tag]={k:dict(n=len(pairs),sign=sum(d[k]*s>0 for d,s in pairs),relative=span([d[k]/d['action_eight']-1 for d,s in pairs])) for k in pairs[0][0]}
    allx=[r[k] for r in rows for k in ['direct','zero'] if k in r]
    out.update(max_upper=max(x['rate_error'] for x in allx if x['expected']),winding=all(x['winding_pass'] for x in allx),min_signal=min(x['minimum'] for x in allx))
    for k in ['shared_action','shared_signal','phase_error','max_tick']:
        out[k]=max(x[k] for x in allx)
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    rows=[]
    for ci in [1,2,4,5]:
        for r in (1,2):
            try:rows.append(collect_result(settings()[ci],r,partial))
            except FileNotFoundError:
                if not partial:raise
    if rows:
        out=dict(rows=rows,summary=totals(rows))
        print(out['summary'])
        if not partial:
            assert len(rows)==8
            Path('dense.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
