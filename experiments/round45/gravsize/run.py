"""Two calibrated responses and their axial propagation on the shared graph."""
import math as m,cmath,json
from pathlib import Path
a=.04;dt=.2
W=range(9)
def lap(u,i):
    return u[i-1]-2*u[i]+u[(i+1)%len(u)]
def hidden():
    # z sine with no y dependence, x-period five. Dominant adjacency eigenpair.
    v=[1.]*5
    def mv(v):
        return [v[i-1]+v[(i+1)%5]+(4+2*m.cos(2*m.pi*i/5))*x for i,x in enumerate(v)]
    for _ in range(300):
        u=mv(v);v=[x/max(u) for x in u]
    y=mv(v)
    assert max(abs(b-y[0]*x) for b,x in zip(y,v))<1.e-13
    return v,8-y[0]
V,K=hidden()
def initial(peak):
    return [.5+(peak*m.exp(-.5*min(i,len(W)-i)**2) if min(i,len(W)-i)<=4 else 0.) for i in W]
def background(peak,ticks):
    z=x=initial(peak)
    out=[]
    for t in range(ticks):
        out.append(x)
        z,x=x,[2*u-z[i]+a*(lap(x,i)-u+.1*u*m.log(u*u)) for i,u in enumerate(x)]
    return out
def measure(row):
    # Uniform one-step central difference under a common increase of every site.
    e=1e-5
    def step(i,h):
        u=row[i]+h
        return 2*u+a*(lap(row,i)-u+.1*u*m.log(u*u))
    return [(2-(step(i,e)-step(i,-e))/(2*e))/a for i in W]
def rates(b):
    return [[.8-.1*m.log(u*u) for u in row] for row in b]
def read(mu,k,clock,base):
    v=[1. if clock else float(i==len(W)-2) for i in W]
    prev=[cmath.exp(-2j*m.asin(.1*m.sqrt(base+k))) if clock else 0.]*len(W)
    values=[]
    for row in mu:
        prev,v=v,[2*x-prev[i]+a*(lap(v,i)-y*x) for i,(x,y) in enumerate(zip(v,row))]
        values.append(v[0 if clock else 2])
    if clock:
        phases=[];p=1;phi=0
        for x in values:
            phi+=cmath.phase(x/p);phases.append(phi);p=x
        return dict(phase=phases,min_abs=min(map(abs,values)))
    t=dt*sum((i+1)*x*x for i,x in enumerate(values))/sum(x*x for x in values)
    return dict(signal=values,centroid=t)
def test(ticks):
    bg=background(1.5,ticks);ref=background(0.,ticks)
    r=rates(ref);s=rates(bg)
    obs=list(map(measure,bg));cal=list(map(measure,ref))
    rows=[]
    for k in (0.,K,4.,8.):
        trials=dict(reference=[[x+k for x in row] for row in r],
                    actual=[[x+k for x in row] for row in s],
                    fixed_exact=[[x/y*(y+k) for x,y in zip(u,v)] for u,v in zip(s,r)],
                    fixed_rest=[[x/y*(y+k) for x,y in zip(u,v)] for u,v in zip(obs,cal)],
                    additive=[[x+k for x in row] for row in obs])
        out={}
        for name,q in trials.items():
            clock=read(q,k,True,r[0][0])
            wave=read(q,k,False,r[0][0])
            out[name]=dict(**clock,**wave)
        def diff(x,y):return m.sqrt(sum((a-b)**2 for a,b in zip(x,y))/sum(b*b for b in y))
        for name,u in out.items():
            u['signal_err']=diff(u['signal'],out['actual']['signal'])
            u['phase_shift']=u['phase'][-1]-out['reference']['phase'][-1]
            u['centroid_shift']=u['centroid']-out['reference']['centroid']
        rows.append(dict(k=k,ratio=m.sqrt((s[0][0]+k)/(r[0][0]+k)),observations=out))
    return dict(ticks=ticks,rows=rows,minimum_abs=min(abs(x) for b in [bg,ref] for row in b for x in row))
def box(width,steps):
    global W
    W=range(width)
    data=test(steps)
    rec=dict(width=width,minabs=data['minimum_abs'],modes=[])
    for row in data['rows']:
        out=row['observations']
        windows=[]
        def time(s):return dt*sum((i+1)*x*x for i,x in enumerate(s))/sum(x*x for x in s)
        def norm(s):return m.sqrt(sum(x*x for x in s))
        for t in (5,12,20,32,48,64,96):
            info=dict(t=t,clear=t<width-6)
            for key,r in out.items():
                y=out['actual']['signal'][:t]
                x=r['signal'][:t]
                info[key]=dict(phase_shift=r['phase'][t-1]-out['reference']['phase'][t-1],
                    centroid_shift=time(x)-time(out['reference']['signal'][:t]),
                    waveform_error=norm([s-v for s,v in zip(x,y)])/norm(y))
            windows.append(info)
        rec['modes'].append(dict(k=row['k'],ratio=row['ratio'],windows=windows,
                  signal=out['actual']['signal'],phase=out['actual']['phase']))
    return rec
def transverse(mxy,p):
    assert mxy%10==0 and p%5==0 and mxy%p==0
    def mode(i,j):
        return V[(i%mxy)%5]*m.sin(2*m.pi*(j%p%5)/5)
    error=max(abs((4-K)*mode(i,j)-mode(i+1,j)-mode(i-1,j)-mode(i,j+i)-mode(i,j-i))
           for i in range(mxy) for j in range(p))
    assert error<1e-13
    return dict(side=mxy,period=p,maximum_residual=error)
if __name__=='__main__':
    boxes=[box(w,96) for w in (9,13,17,25,41,73,105,145,289)]
    large=boxes[-1]
    for b in boxes:
        limit=b['width']-6
        for row,base in zip(b['modes'],large['modes']):
            assert row['ratio']==base['ratio']
            for typ in ('phase','signal'):
                assert row[typ][:limit]==base[typ][:limit]
                row[typ+'_max_change']=max(abs(u-v) for u,v in zip(row[typ],base[typ]))
            for a1,a2 in zip(row['windows'],base['windows']):
                if a1['clear']:assert a1==a2
        print(b['width'],b['minabs'],b['modes'][1]['signal_max_change'])
        for x in b['modes'][1]['windows']:
            if b['width'] in (9,289) or x['t']==20:
                print(x['t'],x['actual'],x['fixed_rest'],x['additive']['waveform_error'])
    print(max(x['additive']['waveform_error'] for b in boxes for row in b['modes'] for x in row['windows']))
    controls=[transverse(m,p) for m,p in [(10,5),(20,5),(40,20),(100,50),(1000,500)]]
    for i in (-1,-2,-3):
        assert boxes[i]['modes']==large['modes']
    print('exact check',max(abs(x['fixed_exact']['waveform_error']-x['fixed_rest']['waveform_error']) for b in boxes for row in b['modes'] for x in row['windows']))
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(boxes=boxes,controls=controls),indent=2)+'\n')
