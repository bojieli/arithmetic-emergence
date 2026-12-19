"""Real log-field tests. Python 3 and C++17."""
import math,json,subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
jobs=[]
def add(p,r,c=1,rate=5,amp=.01):
    t=(p,r,c,rate,8*rate,amp)
    if t not in jobs:jobs.append(t)
    return t
for p in [5,10,20,40,80,160]:
    add(p,1);add(p,p//5)
    if p>=20:add(p,p//5+1)
for c in (0,6):
    add(20,4,c);add(20,1,c)
for r in (1,4,-1,-4):
    add(20,r)
for c in (0,1):
    add(20,1,c,amp=0.)
for r in (1,4):
    add(20,r,1,10)
    add(20,r,1,20)
for p in [5,10,40,80,160]:add(p,1,0)
for p in [10,20,40,80,160]:add(p,1,p//5)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'wave'
    subprocess.run(['c++','-std=c++17','-O3',str(root/'wave.cpp'),'-o',exe],check=True)
    lines=iter(subprocess.check_output([exe],input=''.join(' '.join(map(str,t))+'\n' for t in jobs),text=True).splitlines())
rows={}
for t in jobs:
    p,r,c,d,steps,amp=t
    trace=[list(map(float,next(lines).split())) for _ in range(9)]
    ed=max(abs(l[6]/trace[0][6]-1) for l in trace)
    rows[t]=dict(cfg=t,trace=trace,drift=ed,period=p//math.gcd(p,r))
    print(t,trace[-1][1:4],ed,flush=True)
def diff(a,b):
    return max(abs(i-j) for x,y in zip(rows[a]['trace'],rows[b]['trace']) for i,j in zip(x,y))
repeats=[diff(add(p,p//5),add(5,1)) for p in [10,20,40,80,160]]
print(repeats)
assert max(repeats)<1e-10
assert diff(add(20,4),add(20,4,6))==0.
assert diff(add(20,1),add(20,1,6))>.01
assert diff(add(20,1,0,amp=0.),add(20,1,1,amp=0.))<1e-12
def force_alias(p,carrier,angle):
    values=[]
    for j in range(p):
        a=math.tau*j/p+angle
        z=carrier+.01*math.cos(a)
        values.append(.1*z*math.log(max(1e-100,z*z))*math.cos(a))
    return 2*math.fsum(values)/p
aliases=[]
for p in [5,10,20,40,80,160]:
    err=[]
    for C in [1.,0.]:
        ref=force_alias(4096,C,0.) if C else .001*(2*math.log(.01)+1-2*math.log(2))
        err.append(max(abs(force_alias(p,C,math.tau*k/(p*200))-ref) for k in range(200)))
    aliases.append(dict(P=p,unit=err[0],zero=err[1]))
print(aliases)
assert abs(aliases[0]['zero']-aliases[1]['zero'])<1e-14
assert 2e-11<aliases[0]['unit']<2.2e-11
assert abs(rows[add(20,1)]['trace'][-1][2]+rows[add(20,-1)]['trace'][-1][2])<1e-11
Path(__file__).with_name('results.json').write_text(json.dumps(dict(repeats=repeats,runs=list(rows.values()),aliases=aliases),indent=1)+'\n')
