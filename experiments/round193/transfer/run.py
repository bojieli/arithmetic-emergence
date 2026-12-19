from scorebase import *
def trajectory(filename,c):
    h=.2/c['n'];step=4*c['n']
    z=[list(map(float,r.split()))[20:] for r in Path(filename).read_text().splitlines()[::step]]
    angle=[cmath.phase(complex(a[14],a[15])) for a in z]
    assert maxabs(q-w for q,w in zip(angle,angle[1:]))<pi
    mid=.5*(len(z)-1)
    v=fsum((i-mid)*a for i,a in enumerate(angle))/fsum((i-mid)**2 for i in range(len(z)))*c['W']*h/(.8*tau)
    t=z[-1]
    return dict(speed=v,speed_error=abs(v-c['v']),impulse=(t[3]-t[2])/z[0][0],phase=-cmath.phase(complex(t[4],t[5])))
def contrast(a,b):return 2*(a-b)/(a+b)
def score_pairs(rows):
    groups={}
    for r in rows:
        if r['group']=='rest':continue
        i=(r['m'],r['chi'],r['phase'],r['uniform'])
        groups.setdefault(i,{})[r['beta']]=r
    out=[]
    for key,g in groups.items():
        if len(g)<3:continue
        m,chi,phase,uniform=key
        plus,minus,center=g[.64],g[-.64],g[0.]
        d=dict(m=m,chi=chi,phase=phase,uniform=uniform,ids=[plus['index'],minus['index'],center['index']])
        for l in laws:
            kappa=sqrt(1-.64**2)
            if l=='full':kappa=1/kappa
            d[l]={}
            for k in signals:
                a,b,z=[t['data'][l]['obs'][k] for t in (plus,minus,center)]
                p,q=[t['data'][l]['results'][k]['cycle']['value'] for t in (plus,minus)]
                d[l][k]=dict(contrast=contrast(a,b),predicted=contrast(p,q),contrast_error=abs(contrast(a,b)-contrast(p,q)),
                     reversal=abs((a-b)/rows[0]['data'][l]['obs'][k]),ratio=[a/z,b/z],unchanged=[err(z,a),err(z,b)],plane=[err(kappa*z,a),err(kappa*z,b)])
        out.append(d)
    return out
def score_groups(pairs):
    out={}
    for name,condition in [('uniform',True),('localized',False)]:
        a=[r for r in pairs if r['uniform']==condition]
        if not a:continue
        g=out[name]={}
        for l in laws:
            g[l]={}
            for k in signals:
                h=[r[l][k] for r in a]
                s={p:stats([v for t in h for v in t[p]]) for p in ('unchanged','plane')}
                s['ratio']=span([v for t in h for v in t['ratio']])
                s['contrast']=span([t['contrast'] for t in h])
                s['contrast_error']=stats([t['contrast_error'] for t in h],.02)
                s['reversal']=stats([t['reversal'] for t in h],1.e-5)
                g[l][k]=s
    return out
def evaluate(partial=False):
    verify();refs={};rows=[];blanks=[]
    for c in schedule():
        if partial and not all(Path(f"raw{c['index']*2+b}.txt").exists() for b in [0,1]):continue
        r=row(c,refs)
        r.update(beta=c['beta'],m=c['m'],uniform=c['sw']>100)
        for b,l in enumerate(laws):
            t=trajectory(f"raw{c['index']*2+b}.txt",c)
            r['data'][l]['trajectory']=t
            if c['group']=='rest':
                g=trajectory(f'ref{b}.txt',c)
                r['data'][l]['repeat']={k:err(t[k],g[k]) for k in signals}
        (blanks if c['group']=='blank' else rows).append(r)
    pairs=score_pairs(rows)
    d=dict(rows=rows,blank=blanks,paired=pairs,direction=score_groups(pairs),groups={})
    for g in ('localized_moving','uniform_moving','localized_static','uniform_static','control','all'):
        z=[r for r in rows if r['group']==g or g=='all']
        if z:d['groups'][g]=summarize(z)
    return d
if __name__=='__main__':
    partial='--partial' in sys.argv
    d=evaluate(partial)
    for r in d['rows']:
        print(r['index'],r['m'],r['chi'],r['phase'],r['beta'],r['uniform'],*[format(y,'.4g') for l in laws for y in [r['data'][l]['trajectory']['speed_error'],r['data'][l]['obs']['impulse'],*[r['data'][l]['results']['impulse'][m]['error'] for m in ('energy','cycle','micro')]]])
    if not partial:
        assert len(d['rows'])==61 and len(d['blank'])==2 and len(d['paired'])==20
        Path('results.json').write_text(json.dumps(d,allow_nan=False,indent=2)+'\n')
