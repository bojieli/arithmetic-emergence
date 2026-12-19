from math import pi,sin,sqrt
from pathlib import Path
import json,tempfile,subprocess
def root(fn,upper=1.1):
    a,b=.4,upper
    assert fn(a)<0<fn(b)
    for _ in range(55):
        x=(a+b)/2
        if fn(x)>0:b=x
        else:a=x
    return x
def config(N,P,d,block,e,ratio):
    def f(i,j,h,q):
        D=(sin(pi*j/N)*N*q/pi)**2+(sin(pi*i/P)*P*h/pi)**2
        return sqrt(D+2.3-sqrt(5.29+4.8*D))
    def p(h):return root(lambda q:f(1,1,h,q)+f(4,1,h,q)-f(5,0,h,q))
    h=root(lambda h:f(5,0,h,0)+f(2,3,h,p(h))-f(7,3,h,p(h)),.55)
    assert (sin(pi/P)*P*h/pi)**2>.2
    return N,P,p(h)*ratio,h,d,block,e,0
cfg=[config(12,48,d,b,e,k) for d,e,k in [(32,.03,1),(64,.03,1),(32,.03,1.01),(32,.01,1),(32,.08,1)] for b in [0,5]]
cfg += [(*cfg[2][:-1],i) for i in (1,4,2)]+[config(12,48,64,k,.03,1) for k in (3,6,8)]
cfg.extend((24,96,cfg[0][2],cfg[0][3],64,b,.03,0) for b in (0,5))
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'field'
    subprocess.run(['c++','-std=c++17','-O3','wave.cpp','-o',exe],check=True)
    lines=iter(subprocess.check_output([exe],input=''.join(' '.join(map(str,row))+'\n' for row in cfg),text=True).splitlines())
out=[]
for conf in cfg:
    rows=[list(map(float,next(lines).split())) for _ in range(65)]
    ed=max(abs(x[3]/rows[0][3]-1) for x in rows)
    qd=max(abs(x[4]/rows[0][4]-1) for x in rows)
    peak=max(rows,key=lambda x:x[2])
    print(conf[4:],ed,qd,'peak',peak[:3],'640',rows[32][2],'1280',rows[-1][2])
    assert ed<1e-4 and qd<1e-9
    if conf[5]:assert max(x[1] for x in rows)<1e-8 and conf[5] in (3,5,6,8)
    out.append(dict(config=conf,energy_drift=ed,charge_drift=qd,peak=peak,trace=rows))
Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
