from pathlib import Path
import subprocess,math as m,cmath,tempfile,os,json
def record(n,sub,r,L,v,turns,window,kind):
    raw=subprocess.check_output([exe,*map(str,[n,sub,r,L,kind,turns,v,window])],text=True)
    rows=[list(map(float,l.split())) for l in raw.splitlines()]
    t,d,x,y,c,core,e,q=zip(*rows)
    i=next(i for i,s in enumerate(d) if abs(s)>=turns*L)-1
    def cubic(u,z):
        a,b,f,g=u[i-1:i+3]
        return b+z*((f-a)/2+z*((a+f)/2-b)+(z*z-1)*(g-3*f+3*b-a)/6)
    lo,hi=0,1
    for _ in range(50):
        z=(lo+hi)/2
        if abs(cubic(d,z))<turns*L:lo=z
        else:hi=z
    ret=cubic(t,z)
    peak=complex(cubic(x,z),cubic(y,z))
    fixed=L*turns/abs(v)
    k=min(range(len(t)),key=lambda j:abs(t[j]-fixed))
    Z=complex(x[k],y[k])
    return dict(common_time=t[k],common_phase=cmath.phase(Z),common_amplitude=abs(Z),time=ret,phase=cmath.phase(peak),amplitude=abs(peak),center_strength=min(c),minimum_core=min(core),
        energy_error=max(abs(a/e[0]-1) for a in e),charge_error=max(abs(a/q[0]-1) for a in q),
        trace=[row for j,row in enumerate(rows) if j%n==0])
import random,itertools,functools
from statistics import mean
def wrap(x):return m.remainder(x,m.tau)
@functools.cache
def weights(train,target,affine):
    # Integer signs allow prediction on the circle without selecting any branch.
    possible=[]
    for head in itertools.product(range(-48,49),repeat=len(train)-1):
        a=target-sum(x*y for x,y in zip(head,train))
        if a%train[-1]:continue
        v=head+(a//train[-1],)
        if not affine or sum(v)==1:possible.append(v)
    w=min(possible,key=lambda v:sum(x*x for x in v))
    assert sum(x*x for x in w)<49**2
    return w
def read(n,r,L):
    left,right=[record(n,4,r,L,v,1,1,2) for v in (-.5,.5)]
    return dict(phase=wrap(right['phase']-left['phase']),fixed=wrap(right['common_phase']-left['common_phase']),
                core=min(left['minimum_core'],right['minimum_core']),times=[left['time'],right['time']])
def fit(data):
    out=[]
    for lengths in [(27,28),(27,28,35)]:
        for L in (29,40,55,12):
            for affine in (False,True):
                w=weights(lengths,L,affine)
                for how in ['phase','fixed']:
                    y=wrap(sum(i*data[j][how] for i,j in zip(w,lengths)))
                    out.append(dict(train=lengths,target=L,affine=affine,w=w,how=how,pred=y))
    return out
cases=list(itertools.product((8,16),range(12)))
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'clock'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('clock.cpp'),'-o',exe],check=True)
    data={t:{L:read(*t,L) for L in (27,28,35)} for t in cases}
    forecasts={t:fit(data[t]) for t in cases}
    for t in cases:
        for L in (29,40,55,12):
            data[t][L]=read(*t,L)
rows=[]
for n in [8,16]:
 for idx,rec in enumerate(forecasts[n,0]):
    L=rec['target'];w=rec['w'];how=rec['how']
    errors=[wrap(forecasts[n,r][idx]['pred']-data[n,r][L][how]) for r in range(12)]
    rng=random.Random(2057)
    for sd,offset in [(0,0),(.05,0),(.05,.3)]:
        raw=[wrap(e+(sum(w)-1)*offset+sum(x*rng.gauss(0,sd*m.sqrt(2)) for x in w)) for e in errors for _ in range(200 if sd else 1)]
        loss=mean(1-m.cos(x) for x in raw)
        theory=1-m.exp(-sd**2*sum(x*x for x in w))*mean(m.cos(x+(sum(w)-1)*offset) for x in errors)
        assert abs(loss-theory)<.07
        rows.append(dict(n=n,L=L,train=rec['train'],affine=rec['affine'],how=how,w=w,sd=sd,offset=offset,
                         rms=m.sqrt(mean(x*x for x in raw)),maxerr=max(map(abs,raw)),loss=loss,expectation=theory))
Path('results.json').write_text(json.dumps(dict(summary=rows,cases=[dict(n=n,r=r,data=data[n,r],predictions=forecasts[n,r]) for n,r in cases]),indent=1)+'\n')
