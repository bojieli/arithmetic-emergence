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
import itertools
def wrap(x):return m.remainder(x,m.tau)
def rms(seq):return m.sqrt(sum(x*x for x in seq)/len(seq))
def block(n,L,k,sub):
    samples=[]
    for r in range(12):
        a,b=[record(n,sub,r,L,v,1,1,k) for v in (-.5,.5)]
        theta=m.atan(.5*n*m.sin(m.pi*r/(6*n*n))) if k==2 else m.pi*r/(12*n)
        samples.append(dict(event=wrap(b['phase']-a['phase']),matched=wrap(b['common_phase']-a['common_phase']),predicted=wrap(-2*n*L*theta),core=min(a['minimum_core'],b['minimum_core']),drift=max(a['energy_error'],b['energy_error'])))
    out={}
    for key in ('event','matched','predicted'):
        vals=[x[key] for x in samples]
        residuals=[wrap(vals[i+j]-vals[i]-vals[j]) for i in range(1,12) for j in range(i,12-i)]
        times=[wrap(vals[i*j]-j*vals[i]) for i in range(2,12) for j in range(2,12//i+1) if i*j<12]
        out[key]=dict(add=rms(residuals),mult=rms(times),pairs=len(residuals),products=len(times),error=rms([wrap(x[key]-x['predicted']) for x in samples]))
    print(n,L,k,sub,*[round(out[key]['add'],7) for key in out],round(out['matched']['mult'],7),flush=True)
    return dict(n=n,L=L,kind=k,sub=sub,samples=samples,stats=out)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'clock'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('clock.cpp'),'-o',exe],check=True)
    rows=[block(*t) for t in itertools.product((8,16),(28,35),(2,3),(4,))]
    rows.extend(block(16,35,k,8) for k in (2,3))
assert all(r['stats']['predicted']['add']<1e-10 for r in rows if r['kind']==3)
Path('results.json').write_text(json.dumps(rows,indent=1)+'\n')
