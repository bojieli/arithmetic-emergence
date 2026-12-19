from acquire import *
from itertools import accumulate
from math import isfinite
from statistics import median
g=gamma*E3/E2
def slope(x):
    c=(len(x)-1)*.5
    return sum((i-c)*v for i,v in enumerate(x))/(.8*sum((i-c)**2 for i in range(len(x))))
def bend(x):
    t=(len(x)-1)//4+1
    return slope(x[-t:])-slope(x[:t])
def theta(x):return list(accumulate([-cmath.phase(t*y.conjugate()) for y,t in zip(x,x[1:])],initial=-cmath.phase(x[0])))
def span(v):return [min(v),max(v)]
def maxabs(y):return max(map(abs,y))
def minus(x,y):return [a-b for a,b in zip(x,y)]
def read(c,b):
    run=2*c['index']+b
    d=[list(map(float,t.split())) for t in Path(f'raw{run}.txt').read_text().splitlines()]
    step=c['n']*4
    assert len(d)==c['T']*step+1 and all(q[0]==run and q[1]==j and len(q)==(52 if j%step==0 else 6) and all(map(isfinite,q)) for j,q in enumerate(d))
    sample=d[::step]
    peaks=sample[0][6:12]
    z=list(zip(*(line[12:] for line in sample)))
    def cmpl(k):return [complex(a,b) for a,b in zip(z[k],z[k+1])]
    def center(k,L):return [v*L*.2/c['n']/tau for v in theta([w.conjugate() for w in cmpl(k)])]
    def angular(i):
        k=18*i;A=z[k][0]
        sig=cmpl(k+10);sig1=cmpl(k+12)
        P=minus(z[k+3],z[k+2])
        if not A:
            return dict(momentum=P)
        ph=[-cmath.phase(a/b) for a,b in zip(sig1,sig)]
        ang=[-cmath.phase(y) for y in cmpl(k+4)]
        pos=minus(center(k+8,c['M']),center(k+6,c['M']))
        W=center(k+14,c['W'])
        return dict(A=A,momentum=P,phase=ph,angle=ang,position=pos,nu=slope(theta(sig)),velocity=slope(W),bend=bend(pos),
            minimum=min(abs(t/sig[0]) for t in sig+sig1),peak_phase=maxabs(ph),action=max(abs(v/A-1) for v in z[k]+z[k+1]),free_X=maxabs(minus(center(k+6,c['M']),[0 if not i else c['bx']]*len(sig))))
    probe,src=angular(0),angular(1)
    A=probe['A'];dt=.2/c['n']
    def integral(k):return list(accumulate([s[k]*dt/A for s in d[:-1]],initial=0.))[::step]
    I=integral(2);G=integral(3)
    k=c['modes'][c['probe']];w=k['omega'];R=k['full' if b else 'ratio']
    pred=dict(micro_phase=[-t for t in integral(4)],micro_P=integral(5),mono_phase=[-R*w*t for t in I],mono_P=[R*w*t for t in G])
    observed=dict(phase=probe['phase'][-1],overlap=probe['angle'][-1],impulse=probe['momentum'][-1]/A,source_impulse=src['momentum'][-1]/A,bend=probe['bend'],dx=probe['position'][-1],I=I[-1],G=G[-1])
    neutral=[p-q-r for p,q,r in zip(z[38],z[36],z[37])]
    charged=[a+t for a,t in zip(probe['momentum'],src['momentum'])]
    residual=[a+t for a,t in zip(neutral,charged)]
    out=dict(index=c['index'],n=c['n'],beta=c['beta'],law='full' if b else 'blend',group=c['group'],probe=probe,source=src,observed=observed,peaks=peaks,pred=pred,neutral=neutral,charged=charged,residual=residual,traceI=I,traceG=G)
    checks=dict(peak=max(peaks[::2]),physical=max(peaks[::2])/c['n'],peak_ordinary=max(peaks[1::2]),speed_error=abs(probe['velocity']-c['v']),minimum=probe['minimum'],action=probe['action'],peak_phase=probe['peak_phase'],x=probe['free_X'])
    out['checks']=checks
    if c['group']=='blank':return out
    ref=maxabs(probe['momentum'])
    checks.update(balance=maxabs(residual)/ref if ref else None,omitted=maxabs(charged)/ref if ref else None,source_speed=abs(src['velocity']-(c['v'] if c['comove'] else 0)),source_action=src['action'],source_min=src['minimum'])
    out['errors']={}
    for model,obs in [('micro_phase','overlap'),('mono_phase','overlap'),('mono_phase','phase'),('micro_P','impulse'),('mono_P','impulse')]:
        out['errors'][model+'_'+obs]=abs(pred[model][-1]/observed[obs]-1) if observed[obs] else None
    if I[-1] and G[-1]:
        observed.update(clock=-observed['phase']/(probe['nu']*I[-1]),matched=-observed['overlap']/(probe['nu']*I[-1]),force=observed['impulse']/(w*G[-1]))
        s=1-c['beta']**2
        out['errors'].update(clock=abs((g/s if b else g)/observed['clock']-1),force=abs((g if b else g*s)/observed['force']-1))
    else:out['errors'].update(clock=None,force=None)
    checks['phase_sign']=observed['phase']<0
    checks['matched_sign']=observed['overlap']<0
    checks['impulse_sign']=observed['impulse']*c['bx']>0
    checks['bend_sign']=observed['bend']*c['bx']>0
    return out
def summary(rows):
    d=dict(n=len(rows))
    for key in ['observed','checks','errors']:
        x={}
        for k in rows[0][key]:
            v=[r[key].get(k) for r in rows]
            x[k]=dict(min=min(v),median=median(v),max=max(v),true=sum(v) if type(v[0])==bool else None) if None not in v else None
        d[key]=x
    return d
def evaluate(partial):
    verify()
    rows=[]
    for c in schedule():
        for b in [0,1]:
            try:r=read(c,b)
            except FileNotFoundError:
                if partial:continue
                raise
            rows.append(r)
    out=dict(rows=rows,g=g)
    for law in ['blend','full']:
        z=[r for r in rows if r['law']==law]
        groups={k:[r for r in z if r['group']==k] for k in ['primary','fine']}
        groups.update({str(n):[r for r in groups['primary'] if r['n']==n] for n in [2,4,8]})
        groups['controls']=[r for r in z if r['group'] not in ('fine','primary','blank')]
        out[law]={k:summary(v) for k,v in groups.items() if v}
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    data=evaluate(partial)
    for r in data['rows']:
        if r['group']=='blank':continue
        a=r['observed'];q=r['errors']
        print(r['index'],r['law'],r['n'],r['beta'],*[f'{x:.4g}' if x!=None else '-' for x in [a['phase'],a['impulse'],a.get('clock',0)/g,a.get('force',0)/g,q['micro_phase_overlap'],q['micro_P_impulse'],r['checks']['balance']]])
    if not partial:
        assert len(data['rows'])==46
        Path('results.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
