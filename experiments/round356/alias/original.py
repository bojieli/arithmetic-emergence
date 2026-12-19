from forecast import *
from pathlib import Path
import sys
names=['uniform','q','otherlow','lower','upper','otherhigh','potential']
def collect(partial):
    plan=json.load(open('plan.json'))
    raw=defaultdict(dict)
    times={0}|{2**j for j in range(15)}|{512*j for j in range(1,33)}
    for i in range(8):
        p=Path(f'raw{i}.txt')
        if partial and not p.exists():continue
        for line in p.read_text().splitlines():
            v=line.split();assert len(v)==15
            k,j,t=map(int,v[:3]);vals=list(map(float,v[3:]));key=k,j
            assert all(map(math.isfinite,vals)) and 0<=j<12 and i*8<=k<i*8+7 and t not in raw[key]
            raw[key][t]=vals
    assert all(set(d)==times for d in raw.values())
    if not partial:assert len(raw)==64*12
    curves=[]
    for k,d in enumerate(plan):
        if (k,0) not in raw:continue
        beta=(1+(1+.04*m.f(d['on'])[0])**3)/2
        denom=Eref*d['scale']**2
        for h in range(4):
            for t in sorted(times):
                trial=[]
                for j in range(h*3,h*3+3):
                    a=raw[k,j];v,w=a[t],a[0]
                    z={name:(x-y)/denom for name,x,y in zip(names,v,w)}
                    z.update(high=z['lower']+z['upper'],free=sum(z[key] for key in names[:6]),peak=v[11],
                             launch_error=abs(sum(w[:6])/denom-1-(fseed if j%3!=2 else 0)))
                    z.update(ordinary=z['free']+z['potential'],adjusted=z['free']+beta*z['potential'])
                    trial.append(z)
                odd={k:(trial[0][k]-trial[1][k])/2 for k in trial[0]}
                odd['empty']=trial[2]['q']
                curves.append(dict(case=d['case'],name=d['name'],batch=d['batch'],group=h,period=t,odd=odd,plus=trial[0],minus=trial[1],zero=trial[2]))
    return curves
def summarize(curves):
    fc=json.load(open('forecast.json'))
    end=[r for r in curves if r['period']==P]
    keys=['lower','upper','high','q','free','empty']
    null=[x for x in end if x['name']=='gamma_zero']
    floor={k:20*max([abs(x['odd'][k]) for x in null]+[0.]) for k in keys}
    out={}
    for i,(name,*rest) in enumerate(cases):
        rows=[r for r in end if r['case']==i]
        if not rows:continue
        ref=next(f for f in fc if f['case']==i and f['group']==0)
        def means(group,aligned):
            return {k:mean(x[group][k] for x in rows if (x['group']==0)==aligned) for k in rows[0][group]}
        matched=[(r['odd'],next(x for x in fc if x['case']==i and x['batch']==r['batch'] and x['group']==r['group'])) for r in rows]
        err={k:max(abs(a[k]-b[k]) for a,b in matched)/abs(ref[k]) if ref[k] else None for k in keys}
        unresolved={k:sum(abs(a[k])<=floor[k] for a,b in matched) for k in keys}
        d={k:means(k,True) for k in ('odd','plus','minus','zero')}
        o=d['odd'];c=means('odd',False)
        gain=o['high']/o['q'] if o['q'] else None
        quotient=o['empty']/c['empty'] if c['empty'] else None
        reverse=sum(r['plus']['q']*r['minus']['q']<0 and r['plus']['high']*r['minus']['high']<0 for r in rows if r['group']==0)
        out[name]=dict(**d,random=c,ref=ref,err=err,unresolved=unresolved,gain=gain,contrast=quotient,reverse=reverse)
        print(name,*[f"{o[k]:.6g}" for k in ('q','high','free','ordinary','adjusted','empty')],gain,quotient,reverse)
        if name in ('driven','half','quarter','reversed'):print('error',err,'unresolved',unresolved)
    if 'driven' in out:
        d=out['driven']
        primary=d['odd']
        print('floor',floor)
        print('raw gains',*[d[s][k] for s in ('plus','minus') for k in ('q','high')])
        for name in ('detuned','static','static_tuned'):
            if name not in out:continue
            print('suppression',name,*[abs(out[name]['odd'][k]/primary[k]) for k in ('q','high')])
    return dict(floor=floor,summary=out,max_field=max(v[g]['peak'] for v in curves for g in ('plus','minus','zero')),
                launch_error=max(v[g]['launch_error'] for v in curves for g in ('plus','minus','zero')))
if __name__=='__main__':
    partial='--partial' in sys.argv
    z=collect(partial)
    d=summarize(z)
    if not partial:
        json.dump(d,open('results.json','w'),indent=1)
        with open('curves.jsonl','w') as out:
            for r in z:print(json.dumps(r),file=out)
