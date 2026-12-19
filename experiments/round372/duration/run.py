import numpy as np
from pathlib import Path
import math,json,sys
def fit(x,y):
    a,b=np.polyfit(x,y,1)
    return float(a),float(np.sqrt(np.mean((y-a*x-b)**2)))
def inspect(d):
    z=np.loadtxt(d['name']+'.dat')
    assert z.shape==(d['T']+1,82) and np.isfinite(z).all()
    t=z[:,0];h=z[:,1:65].T;g=z[:,65:].T
    assert np.max(abs(t-np.arange(d['T']+1)))==0
    N,R=d['N'],d['R']
    A=h[30];E=h[10]; W=h[59]/A;X=h[57]/A;Y=h[58]/A
    Wenergy=h[62]/E
    Wwt=h[61]/(A+2*h[31])
    rms=np.sqrt(h[41]/A-X**2-Y**2-W**2)
    rw=np.sqrt(h[60]/A-W**2)
    coreW=W+g[12]/g[1]
    coreA=g[1]/A[0];coreE=g[3]/E[0]
    out=dict(d,initial=float(A[0]),energy0=float(E[0]),rms0=float(rms[0]),
        end=float(W[-1]),energy_center=float(Wenergy[-1]),combined_center=float(Wwt[-1]),core_center=float(coreW[-1]),
        max_transverse=float(np.max(np.hypot(X,Y))),rms=float(rms[-1]),width_ratio=float(rms[-1]/rms[0]),
        wratio=float(rw[-1]/rw[0]),action=float(A[-1]/A[0]),core=float(coreA[-1]),coreE=float(coreE[-1]),coremin=float(coreA.min()),
        r2=float(h[31,-1]/A[0]),loss=float(h[11,-1]/E[0]),
        balance=float(abs((E+h[11])/E[0]-1).max()),damping_margin=float(N/2-16-d['args'][10]-2*R-np.max(np.abs(W))),
        center_damping_margin=float(N/2-16-d['args'][10]-np.max(np.abs(W))),
        coreRms=float(math.sqrt(g[13,-1]/g[1,-1]-(coreW[-1]-W[-1])**2)))
    series=dict(t=t,W=W,Wenergy=Wenergy,rms=rms,coreW=coreW,core=coreA,loss=h[11]/E[0])
    for name,idx in [('phase',4),('demod',6),('point',8)]:
        a=g[idx]+1j*g[idx+1]
        y=-np.unwrap(np.angle(a))
        series[name]=y-y[0]
        out[name+'_jump']=float(np.max(abs(np.diff(y))))
        out[name+'_min']=float(min(abs(a))/abs(a[0]))
        if name!='point':out[name+'_coherence']=float(np.min(abs(a)/g[14]))
    for win,idx in [('first',t<=d['T']/2),('late',t>=d['T']/2),('all',t>=0)]:
        v={}
        for name in ('W','Wenergy','coreW','phase','demod','point'):
            v[name],v[name+'_noise']=fit(t[idx],series[name][idx])
        out[win]=v
    out['moving']=bool(abs(W[-1])>.5*R and out['late']['W']*d['k']>0)
    out['confined']=bool(out['core']>=.5 and out['width_ratio']<2)
    return out,{k:list(map(float,v)) for k,v in series.items()}
def score(partial):
    data={};series={}
    for d in json.load(open('plan.json')):
        if partial and not Path(d['name']+'.dat').exists():continue
        data[d['name']],series[d['name']]=inspect(d)
    for key,d in data.items():
        rest=data[f"{d['group']}_{d['R']}_0"]
        for win in ('first','late','all'):
            a=d[win];ref=rest[win]
            v=a['W'];ratio=a['phase']/ref['phase'];expect=math.sqrt(1-v*v)
            for k in ('phase','demod','point'):a[k+'_ratio']=a[k]/ref[k]
            a.update(slow=1-ratio,expected=expect,residual=ratio/expect-1,
                     shift_error=(ratio-expect)/(1-expect) if abs(v)>.01 else None,
                     free=(d['omega']-d['k']*d['v'])/rest['omega'],ratio_pass=abs(ratio/expect-1)<.01)
        x=d['late']
        print(key,*[f'{v:.6g}' for v in [d['end'],d['core'],d['width_ratio'],d['loss'],d['damping_margin'],d['v'],x['W'],x['phase_ratio'],x['expected'],x['residual'],x['point_ratio'],d['phase_coherence']]])
    if not partial:
        json.dump(data,open('results.json','w'),indent=1,allow_nan=False)
        json.dump(series,open('series.json','w'),allow_nan=False)
        for R in [16,20]:
            u=np.loadtxt(f'replay{R}.dat')[:,:58];v=np.loadtxt(f'ref{R}.txt')
            print('audit',R,np.max(abs(u-v)),np.max(abs(u-v)/(1+abs(v))))
if __name__=='__main__':score('--partial' in sys.argv)
