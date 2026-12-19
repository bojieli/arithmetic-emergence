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
def test(cfg):
    n,sub,r,L,v,turns,window=cfg
    J=m.sin(m.tau*r/(12*n*n))*n*n;theta=m.atan(J/(2*n))
    predicted=-m.copysign(turns,v)*L*n*theta
    limit=-m.copysign(turns,v)*L*m.pi*r/12
    ref,tw,raw=[record(*cfg,k) for k in (0,1,2)]
    diff=m.remainder(tw['phase']-ref['phase'],m.tau)
    residual=m.remainder(diff-predicted,m.tau)
    assert abs(tw['common_time']-ref['common_time'])<1e-8
    common=m.remainder(tw['common_phase']-ref['common_phase'],m.tau)
    print(cfg,round(common,6),round(m.remainder(common-predicted,m.tau),6),round(predicted,6),round(diff,6),round(residual,9),round(tw['time'],6),round(tw['time']-ref['time'],7),round(tw['minimum_core'],5),round(tw['amplitude'],6),round(tw['energy_error'],10),flush=True)
    assert abs(raw['time']-tw['time'])<1e-7 and abs(m.remainder(raw['phase']-tw['phase'],m.tau))<1e-6
    return dict(compact=bool(window),common=common,common_error=m.remainder(common-predicted,m.tau),n=n,sub=sub,r=r,L=L,v=v,turns=turns,predicted=predicted,continuum=limit,difference=diff,error=residual,reference=ref,twisted=tw,original=raw)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'clock'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('clock.cpp'),'-o',exe],check=True)
    configs=[(n,4,r,L,.5,1) for n in (2,4,8) for r,L in [(0,36),(1,12),(1,24),(1,30),(1,36),(1,48),(2,36),(3,30)]]
    configs.extend([(8,4,1,30,-.5,1),(8,4,1,30,.5,2),(8,8,1,30,.5,1),(8,4,1,36,.3,1)])
    configs=[(*cfg,1) for cfg in configs]+[(n,4,1,L,.5,1,0) for n in [2,4,8] for L in (12,36)]
    runs=list(map(test,configs))
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=1)+'\n')
