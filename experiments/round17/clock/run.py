from radial import solve
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os,subprocess,tempfile,json,math
data={mu:solve(32,160,mu) for mu in (2,3)}
def test(cfg):
    n,m,H,W,v0,A,mu=cfg
    mass,f=data[mu]
    s=f'{n} {m} 20 {H} {W} {len(f)-1} {v0} {A} {mu}\n'+'\n'.join(map(str,f))+'\n'
    raw=subprocess.check_output([exe],input=s,text=True)
    t,e,p,q,x,y,err=map(list,zip(*[map(float,l.split()) for l in raw.splitlines()]))
    assert all(math.isfinite(u) for seq in [t,e,p,q,x,y,err] for u in seq)
    speed=sum((a-10)*b for a,b in zip(t,x))/sum((a-10)**2 for a in t)
    r=dict(cells=n,substeps=m,H=H,W=W,speed=v0,amplitude=A,mu=mu,mass=mass,
        measured_speed=speed,dx=x[-1]-x[0],e_drift=max(abs(u/e[0]-1) for u in e),p_abs=max(abs(u-p[0]) for u in p),degree_error=max(abs(u-1) for u in q),constraint=max(err),trace=dict(t=t,E=e,P=p,Q=q,Z=x,readout=y))
    print(cfg,r['dx'],r['degree_error'],r['e_drift'],flush=True)
    return r
conditions=[(mu,n,m,H,W) for mu in (2,3) for n,m,H,W in [(8,48,8,13),(12,64,8,13),(8,96,8,13),(8,48,10,16)]]
cases=[(n,m,H,W,s,a,mu) for mu,n,m,H,W in conditions for s in (0,.6) for a in (.025,-.025)]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'sk'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('evolve.cpp'),'-o',exe],check=True)
    with ThreadPoolExecutor(4) as pool:runs=list(pool.map(test,cases))
import json,math
from pathlib import Path
def freq(y,start):
    t=[i/16 for i in range(16*start,len(y))]
    src=y[16*start:]
    w=[math.sin(math.pi*i/(len(t)-1))**2 for i in range(len(t))]
    mean=sum(a*b for a,b in zip(w,src))/sum(w)
    sig=[a*(b-mean) for a,b in zip(w,src)]
    def power(q):
        # Horner Fourier transform
        s=0;z=complex(math.cos(q/16),math.sin(q/16))
        for u in sig:s=s*z+u
        return abs(s)**2
    peak=max(range(10,151),key=lambda i:power(i*.04))
    l=(peak-1)*.04;r=(peak+1)*.04
    for _ in range(35):
        a=(2*l+r)/3;b=(l+2*r)/3
        if power(a)>power(b):r=b
        else:l=a
    return (l+r)*.5
def analyze(runs):
    output=[]
    for i in range(0,len(runs),4):
        a,b,d,e=runs[i:i+4]
        mu=a['mu'];h=a['cells'];sub=a['substeps'];H=a['H']
        for p,q,label in [(0,2,'expanded'),(1,3,'compressed'),(-1,-1,'paired')]:
            if p>=0:
                rst=runs[i+p]['trace']['readout'];mov=runs[i+q]['trace']['readout']
                speed=runs[i+q]['measured_speed']
            else:
                def diff(x,y):return [(u-v)/2 for u,v in zip(x['trace']['readout'],y['trace']['readout'])]
                rst=diff(a,b);mov=diff(d,e)
                speed=(d['measured_speed']+e['measured_speed'])/2
            pred=math.sqrt(1-speed*speed)
            windows=[]
            for t in (0,4,8):
                rest=freq(rst,t);moving=freq(mov,t)
                windows.append(dict(start=t,rest=rest,moving=moving,ratio=moving/rest,error=moving/rest-pred))
            print(mu,h,sub,H,label,round(speed,6),round(pred,6),[round(x['ratio'],6) for x in windows],round(windows[1]['rest'],6))
            output.append(dict(case=i//4,mu=mu,n=h,label=label,speed=speed,reference=pred,windows=windows))
    return output
results=analyze(runs)
assert len(results)==24
assert max(x['degree_error'] for x in runs)<.02
Path(__file__).with_name('results.json').write_text(json.dumps(dict(runs=runs,results=results),indent=1)+'\n')
