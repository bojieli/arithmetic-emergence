from pathlib import Path
from math import exp,sqrt,fsum
import json,random
rng=random.Random(95331)
def time(N,A,e=None):
    return A/N/(sqrt(1-(N/e)**2) if e else 1)
def infer(l,t,e):
    if l<=0 or l>=t:return None
    n=e*sqrt(1-(l/t)**2)
    return n,n*l
cells=[]
for i in range(48):
    x=(i+.5)/48
    u=.09*exp(-60*(x-.31)**2)
    v=.06*exp(-95*(x-.68)**2)
    cells.append((exp(-u-v/3),exp(.6*u+v)))
def endpoints(seq,e):
    out=[0.]
    for n,a in seq:out.append(out[-1]+time(n,a,e))
    return out
def rms(x):return sqrt(fsum(t*t for t in x)/len(x))
for e in (None,1.01,1.25,2,10):
    assert abs(endpoints(cells,e)[-1]-endpoints(cells[::-1],e)[-1])<1e-12
rows=[]
for e in (1.05,1.25,2,10):
    for noise in (0,1e-4,1e-3,.01):
        errors=[[],[],[]];bad=0;blocked=0
        for _ in range(100 if noise else 1):
            delays=[]
            for speed in (None,e):
                t=[v+rng.gauss(0,noise) for v in endpoints(cells,speed)]
                delays.append([b-a for a,b in zip(t,t[1:])])
            for (n,a),(l,t) in zip(cells,zip(*delays)):
                sol=infer(l,t,e)
                if not sol:bad+=1;continue
                nn,aa=sol
                if nn>=1.6:blocked+=1;continue
                for arr,v in zip(errors,[nn/n-1,aa/a-1,time(nn,aa,1.6)/time(n,a,1.6)-1]):arr.append(v)
        rows.append(dict(energy=e,noise=noise,invalid=bad,blocked=blocked,valid=len(errors[0]),relative_rms=[rms(x) for x in errors]))
        if noise==0:assert max(rows[-1]['relative_rms'])<1e-10
        if noise==.001:print(rows[-1])
out=dict(rows=rows,light_only_rms=rms([time(n/a,1,1.6)/time(n,a,1.6)-1 for n,a in cells]))
print(out['light_only_rms'])
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
