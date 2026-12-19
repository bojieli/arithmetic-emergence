from pathlib import Path
import os,subprocess,json,tempfile,math as m,cmath
from concurrent.futures import ThreadPoolExecutor
def run(cfg):
    n,sub,L,r,s,diag,seed,A,phase,sep,mask=cfg
    raw=subprocess.check_output([exe,*map(str,cfg)],text=True)
    fields='t E Q I re im neutral first second sum difference reversed'.split()
    t=[dict(zip(fields,map(float,row.split()))) for row in raw.splitlines()]
    for x in t:x['outside']=1-(x['neutral'] if seed else 0)-x['first']-x['second']
    peak=max(t,key=lambda u:u['sum'])
    E=max(abs(u['E']/t[0]['E']-1) for u in t)
    Q=max(abs(u['Q']/t[0]['Q']-1) for u in t)
    print(cfg,peak['t'],peak['sum'],peak['outside'],t[-1]['sum'],E,flush=True)
    return dict(config=cfg,peak=peak,energy_drift=E,charge_drift=Q,trace=t)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pulse'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('pulses.cpp'),'-o',exe],check=True)
    configs=[(n,4,30,1,4,1,seed,.3,0,16) for n in (2,4) for seed in (0,1)]
    configs.extend((4,4,30,r,s,diag,seed,.3,0,16) for r,s,diag in [(-1,-4,1),(-1,3,1),(1,2,1),(1,4,0)] for seed in [0,1])
    configs.extend([(4,8,30,1,4,1,1,.3,0,16),(4,4,36,1,4,1,1,.3,0,16),(4,4,30,1,4,1,1,.3,1.2,16)])
    configs=[(*c,3) for c in configs]+[(4,4,30,1,4,1,1,.3,0,16,mask) for mask in (1,2,0)]
    with ThreadPoolExecutor(3) as pool:runs=list(pool.map(run,configs))
def projection(p,r,s,seed,b,c):
    data=[]
    for j in range(p):
        z=cmath.exp(1j*m.tau*j/p)
        u=seed+b*z**r+c*z**s
        data.append(.1*u*m.log(max(abs(u)**2,1e-100))*z**(-r-s))
    return sum(data)/p
checks=[]
for p in (48,192,768):
    for r,s in [(2,5),(1,4),(-1,3),(-2,-5)]:
        for A in (.2,.1,.05,.025):
            for theta in (0.,.73):
                seed=cmath.exp(1j*theta)
                b=A*cmath.exp(.4j);c=.8*A*cmath.exp(-.7j)
                isolate=lambda x,y:projection(p,r,s,seed,x,y)
                mixed=isolate(b,c)-isolate(b,0)-isolate(0,c)+isolate(0,0)
                ref=.1*b*c/seed
                checks.append(dict(p=p,r=r,s=s,A=A,theta=theta,measured=[mixed.real,mixed.imag],predicted=[ref.real,ref.imag],relative_error=abs(mixed/ref-1)))
assert max(z['relative_error'] for z in checks if z['p']==192 and z['r']==2)<1e-9
assert runs[2]['peak']['sum']<1e-25 and runs[3]['peak']['sum']>1e-5
Path(__file__).with_name('results.json').write_text(json.dumps(dict(runs=runs,checks=checks),indent=1)+'\n')
