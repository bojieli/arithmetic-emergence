"""Interpret periodic scalar records. All distances and velocities use physical units."""
from pathlib import Path
from math import hypot,sqrt,fsum,remainder,isfinite,log
import json
def read(name,partial=False):
    file=Path(name+'.txt')
    if partial and not file.exists():file=Path(name+'.part')
    cfg=json.loads(Path(name+'.json').read_text())
    rows=[]
    for line in file.read_text().splitlines():
        if line.startswith('failed'):raise ArithmeticError(line)
        v=list(map(float,line.split()))
        assert len(v)==23 and all(map(isfinite,v))
        if rows:assert int(v[1])>int(rows[-1][1])
        rows.append(v)
    assert not rows or rows[0][1]==0
    if not partial:assert rows[-1][1]==cfg['steps'] or rows[-1][20]>1e6
    return cfg,rows
def analysis(name,source=17,partial=False):
    cfg,rows=read(name,partial)
    v0=rows[0]
    def amp(v):return hypot(v[3],v[4])
    def radial(v):return sqrt(v[7]/v[5])
    def axial(v):return sqrt(v[10]/v[5])
    dt=.2/cfg.get('divisor',1)
    out={};x0=v0[2];x=x0
    for v in rows:
        j=int(v[1])
        x+=remainder(v[2]-x,.2*cfg['n'])
        out[j]=dict(t=j*dt,x=x,core=v[14]/v0[13],total=v[13]/v0[13],
                    amp=amp(v)/amp(v0),radial=radial(v)/radial(v0),axial=axial(v)/axial(v0),
                    resultant=v[11]/v[5],contrast=v[5]/v0[5],
                    mean=v[15],rms=sqrt(v[16]),M=v[17],weighted=v[source],
                    peakmean=v[19],peak=v[20],Spos=v[21],Sneg=v[22])
    def crossing(i):return next((v['t'] for v in out.values() if v['peak']>i),None)
    last=max(out);z=out[last]
    stable=z['peak']<=1e6
    summary=dict(samples=len(rows),configuration=cfg,last_tick=last,survived=stable,last=z,
             crosses={str(a):crossing(a) for a in (200,1000,1e6)},
             largest_abs_mean=max(abs(r['mean']) for r in out.values()),largest_local=max(r['peakmean'] for r in out.values()),
             peak=max(r['peak'] for r in out.values()),min_resultant=min(r['resultant'] for r in out.values()),
             mean1=out[1]['mean'],predicted_kick=dt**2*cfg['gamma']*out[0]['weighted'],
             firstSource=out[0]['weighted'],first_M=v0[17])
    if 'variant' in cfg:
        summary['first_negative']=next((r[1]*dt for r in rows if r[18]>0),None) if cfg['variant'] in (0,3) else None
        summary['half']=next((r[1]*dt for r in rows if max(cfg['gamma']*r[21],-cfg['gamma']*r[22])>.5),None)
    if stable:
        q=[r for t,r in out.items() if t>=last*.75]
        z1=q[0];v=(z['x']-z1['x'])/(z['t']-z1['t'])
        summary['tail']=dict(start=z1['t'],velocity=v,relative_speed_drift=v/cfg['speed']-1,
                min_core=min(w['core'] for w in q),min_amp=min(w['amp'] for w in q),
                mean_neutral=fmean([w['mean'] for w in q]),mean_weighted=fmean([w['weighted'] for w in q]))
        summary['quarters']=[]
        for j in range(4):
            interval=[v for n,v in out.items() if last*j/4<=n<=last*(j+1)/4]
            start,end=interval[0],interval[-1]
            summary['quarters'].append((end['x']-start['x'])/(end['t']-start['t']))
    return out,summary
def fmean(vals):return fsum(vals)/len(vals)
def compare(a,b,through):
    ticks=[j for j in a if j in b and j<=through]
    return {k:max(abs(a[j][k]-b[j][k]) for j in ticks) for k in ('x','amp','core','total','radial','axial','mean','peak','peakmean')}
def checks(a,b):
    r=a['last'];t=a['tail']
    return dict(amplitude=t['min_amp']>=.75,core=t['min_core']>=.75,radial=r['radial']<=1.6,
                axial=r['axial']<=2.6,speed=abs(t['velocity']/b['tail']['velocity']-1)<=.1)
def impulse(a,cfg):
    # Project the measured mean onto the reference uniform linear neutral mode.
    f0=-.8+.2*log(84.79318771573914);r=1+.04*f0
    e=(1,r,r,1)
    x={};g=cfg['gamma'];summed=0.;ideal=0.
    for j in range(1,min(max(a),128)+1):
        summed+=.04*e[(j-1)%4]*g*a[j-1]['weighted']
        ideal+=.04*e[(j-1)%4]*g*a[j-1]['M']
        W=e[(j-1)%4]*a[j]['mean']-e[j%4]*a[j-1]['mean']
        if j in (1,2,4,8,16,32,40,48,64,128):
            x[j]=dict(response=W,direct=summed,unsaturated=ideal,excess=W-summed)
    return x
