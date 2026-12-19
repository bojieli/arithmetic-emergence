"""Two calibrated responses and their axial propagation on the shared graph."""
import math as m,cmath,json
from pathlib import Path
a=.04;dt=.2
W=range(9)
def lap(u,i):
    return u[i-1]-2*u[i]+u[(i+1)%9]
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
    return [.5+peak*m.exp(-.5*min(i,9-i)**2) for i in W]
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
    v=[1. if clock else float(i==7) for i in W]
    prev=[cmath.exp(-2j*m.asin(.1*m.sqrt(base+k))) if clock else 0.]*9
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
        print(ticks,k,rows[-1]['ratio'],[(name,*(round(u[v],7) for v in ('phase_shift','centroid_shift','signal_err','min_abs'))) for name,u in out.items()])
    return dict(ticks=ticks,rows=rows,minimum_abs=min(abs(x) for b in [bg,ref] for row in b for x in row))
def verify(result):
    # Full y-independent invariant subspace with x,z,w coupled explicitly.
    pts=[(i,j,k) for i in range(10) for j in range(5) for k in W]
    def ix(i,j,k):return ((i%10)*5+j%5)*9+k%9
    def near(i,j,k):return [ix(i-1,j,k),ix(i+1,j,k),ix(i,j+i,k),ix(i,j-i,k),ix(i,j,k-1),ix(i,j,k+1)]
    G=[near(*p) for p in pts]
    shape=[V[i%5]*m.sin(2*m.pi*j/5) for i,j,k in pts]
    norm=sum(x*x for x in shape[2::9])
    ref=rates(background(0,1))[0][0]
    step=cmath.exp(-2j*m.asin(.1*m.sqrt(ref+K)))
    def trajectory(clock,imag,eps):
        base=initial(1.5)
        x=[base[k]+eps*amp*((0 if imag else 1) if clock else int(k==7)) for (_,_,k),amp in zip(pts,shape)]
        z=[base[k]+eps*amp*((step.imag if imag else step.real) if clock else 0) for (_,_,k),amp in zip(pts,shape)]
        values=[]
        r=0 if clock else 2
        for t in range(result['ticks']):
            z,x=x,[2*u-y+a*(sum(x[j] for j in row)-7*u+.1*u*m.log(u*u)) for u,y,row in zip(x,z,G)]
            values.append(sum(p*y for p,y in zip(shape[r::9],x[r::9]))/norm)
        return values
    checks=[]
    for eps in (1.e-4,1.e-5,1.e-6):
        def diff(clock,imag):
            return [(x-y)/(2*eps) for x,y in zip(trajectory(clock,imag,eps),trajectory(clock,imag,-eps))]
        obs=result['rows'][1]['observations']['actual']
        actual=diff(False,False)
        err=m.sqrt(sum((x-y)**2 for x,y in zip(obs['signal'],actual))/sum(x*x for x in obs['signal']))
        phase_err=max(abs(cmath.phase(complex(x,y)*cmath.exp(-1j*p))) for x,y,p in zip(diff(True,False),diff(True,True),obs['phase']))
        checks.append(dict(eps=eps,signal_error=err,phase_error=phase_err))
    return checks
if __name__=='__main__':
    data=[test(t) for t in (12,20,32)]
    tests=verify(data[-1])
    print(tests)
    print(max(q['observations']['additive']['signal_err'] for d in data for q in d['rows']))
    assert tests[-1]['signal_error']<1.e-7 and tests[-1]['phase_error']<1.e-7
    assert all(q['observations']['additive']['signal_err'] < 1.e-6 for d in data for q in d['rows'])
    assert data[1]['rows'][1]['observations']['fixed_rest']['signal_err']>.25
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(tests=tests,shape=V,K=K,experiments=data),indent=2)+'\n')
