from acquire import *
from math import isfinite,fsum
from statistics import median
laws=['blend','full']
signals=['impulse','phase']
models=['micro','energy','initial','cycle','charge','raw','energy2','cycle2']
def span(v):return [min(v),max(v)]
def maxabs(v):return max(map(abs,v))
def err(x,y):return abs(x/y-1) if y else None
def stats(v,limit=.1):
    w=[x for x in v if x is not None and isfinite(x)]
    if not w:return dict(n=len(v),passes=0)
    return dict(n=len(v),passes=sum(x<=limit for x in w),median=median(w),max=max(w),worst=v.index(max(w)))
def read(c,b):
    i=2*c['index']+b
    z=[list(map(float,t.split())) for t in Path('raw%d.txt'%i).read_text().splitlines()]
    h=.2/c['n'];step=4*c['n'];sample=z[::step]
    assert len(z)==c['T']*step+1 and all(t[0]==i and t[1]==k and len(t)==(65 if k%step==0 else 14) and all(map(isfinite,t)) for k,t in enumerate(z))
    peaks=z[0][14:20]
    p=[t[20:] for t in sample];A=p[0][0]
    phase=[-cmath.phase(complex(t[4],t[5])) for t in p]
    impulse=[(t[3]-t[2])/A for t in p]
    broad=[complex(t[10],t[11]) for t in p]
    broad1=[complex(t[12],t[13]) for t in p]
    broadphase=[-cmath.phase(a/b) for a,b in zip(broad1,broad)]
    if c['group']=='blank':
        return dict(phase=maxabs(phase),impulse=maxabs(impulse),broad=maxabs(broadphase),peak=max(peaks[::2]))
    init=dict(zip(['norm','blend','full','action'],z[0][10:14]))
    init['prev_norm']=p[0][44]
    init['P']=p[0][40]
    O=dict(impulse=impulse[-1],phase=phase[-1])
    controls=dict(peak=max(peaks[::2]),minimum=min(abs(x/broad[0]) for x in broad+broad1),probe_action=maxabs(t[i]/A-1 for t in p for i in [0,1]),src_drift=max(maxabs(t[13]-init['action'] for t in z),maxabs(t[19]-init['action'] for t in p)),max_source_action=maxabs(t[13] for t in z))
    def integrate(k):return h*fsum(t[k] for t in z[:-1])/A
    micro=dict(impulse=integrate(5),phase=-integrate(4))
    aux=dict(impulse=integrate(9),phase=-integrate(8))
    def avg(k,j):
        T=c['period']/h
        return fsum(max(0,min((j+1)*T,i+1)-max(j*T,i))*t[k] for i,t in enumerate(z[:-1]))/T
    windows=[dict(norm=avg(10,j),bond=avg(11+b,j)) for j in (0,1)]
    return dict(obs=O,initial=init,controls=controls,micro=micro,aux=aux,windows=windows,broad=broadphase[-1])
def row(c,refs):
    d={k:read(c,b) for b,k in enumerate(laws)}
    r={k:c[k] for k in ('index','n','group','q','chi','phase','bw','rotation','period','initial','error')}
    r['data']=d
    if c['group']=='blank':return r
    n=c['n']
    if c['group']=='rest':refs[n]=r
    ref=refs[n];target=c['initial'];original=ref['initial']
    r['energy_error']=err(target['energy'],original['energy'])
    for l in laws:
        x=d[l];w=ref['data'][l];ctrl=x['controls']
        ctrl['source_action']=ctrl['src_drift']/original['action']
        ctrl['relative_action']=ctrl['max_source_action']/original['action']
        ctrl['launch_error']=max(abs(x['initial'][k]-target[k])/original[k] for k in ('norm','blend','full','action','prev_norm'))
        x['results']={}
        for k in signals:
            m=x['obs'][k];y0=w['obs'][k]
            refs0=w['windows'];a=x['windows']
            shape=[y0*x['aux'][k]/w['aux'][k]*v['norm']/u['norm'] for u,v in zip(a,refs0)]
            h=[g*u['bond']/v['bond'] for g,u,v in zip(shape,a,refs0)]
            preds=dict(micro=x['micro'][k],energy=shape[0]*target['energy']/original['energy'],
                initial=shape[0]*target[l]/original[l],cycle=h[0],charge=shape[0]*abs(target['action'])/original['action'],
                raw=x['aux'][k]*a[0]['bond']/a[0]['norm'],energy2=shape[1]*target['energy']/original['energy'],cycle2=h[1])
            x['results'][k]={p:dict(value=v,error=err(v,m),sign=v*m>0) for p,v in preds.items()}
    return r
def summarize(rows):
    out=dict(n=len(rows))
    for l in laws:
        out[l]={}
        z=[r['data'][l] for r in rows]
        out[l]['checks']={m:span([x['controls'][m] for x in z]) for m in z[0]['controls']}
        for k in signals:
            g={}
            for p in models:
                d=[x['results'][k][p] for x in z]
                h=stats([x['error'] for x in d],.01 if p=='micro' else .1)
                h['sign']=sum(x['sign'] for x in d)
                if 'worst' in h:h['worst_id']=rows[h['worst']]['index']
                g[p]=h
            out[l][k]=g
    return out
def paired(rows,refs):
    idx={(r['n'],r['q'],r['bw'],r['chi'],r['phase']):r for r in rows if not r['rotation']}
    g=[]
    for r in rows:
        n,q,ofs,chi,phase=[r[k] for k in ('n','q','bw','chi','phase')]
        plus=idx.get((n,q,ofs,1,0));minus=idx.get((n,q,ofs,-1,0))
        target=None
        if r['rotation']:group='rotation';target=idx.get((n,q,ofs,chi,phase))
        elif chi==-1 and ofs==0:group='sign';target=plus
        elif chi==0 and phase==2:group='zero';target=idx.get((n,q,ofs,0,0))
        elif r['group']=='biased' and plus and minus:group='biased';target=idx.get((n,q,ofs,0,phase))
        if not target:continue
        record=dict(index=r['index'],target=target['index'],n=n,q=q,bw=ofs,group=group)
        for l in laws:
            record[l]={}
            for k in signals:
                def y(t):return t['data'][l]['obs'][k]
                if group=='biased':
                    a=sqrt((1+chi)/2);b=sqrt((1-chi)/2)
                    def amplitude(t):return schedule_amplitudes[t['index']]**2
                    yp=y(plus)/amplitude(plus);ym=y(minus)/amplitude(minus);yz=y(target)/amplitude(target)
                    mix=a*a*yp+b*b*ym
                    coherent=mix+2*a*b*(yz-.5*(yp+ym))
                    record[l][k]=dict(naive=err(mix*amplitude(r),y(r)),coherent=err(coherent*amplitude(r),y(r)))
                else:
                    record[l][k]=dict(value=y(r)/y(target),reference=abs((y(r)-y(target))/y(refs[n])))
        g.append(record)
    return g
schedule_amplitudes={c['index']:c['source'] for c in schedule()}
def evaluate(partial=False):
    verify();refs={};rows=[];blanks=[]
    for c in schedule():
        if partial and not all(Path(f"raw{c['index']*2+b}.txt").exists() for b in [0,1]):continue
        z=row(c,refs)
        (blanks if z['group']=='blank' else rows).append(z)
    d=dict(rows=rows,blank=blanks,paired=paired(rows,refs),groups={})
    for g in ('balanced','sign','biased','coarse','fine','rotation','zero','all'):
        z=[r for r in rows if r['group']==g or (g=='zero' and r['group']=='balanced' and r['phase']==2) or g=='all']
        if z:d['groups'][g]=summarize(z)
    return d
if __name__=='__main__':
    partial='--partial' in sys.argv
    out=evaluate(partial)
    for r in out['rows']:
        print(r['index'],r['n'],r['q'],r['chi'],r['phase'],r['bw'],*[format(y,'.5g') for l in laws for y in [r['data'][l]['obs']['impulse'],*[r['data'][l]['results']['impulse'][m]['error'] for m in ('energy','cycle','micro')]]])
    if not partial:
        assert len(out['rows'])==81 and len(out['blank'])==1
        Path('results.json').write_text(json.dumps(out,allow_nan=False,indent=2)+'\n')
