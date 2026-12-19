from radial import solve
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os,subprocess,tempfile,json,math
res,f,v=solve(24,160,2)
base=''.join(f'{a} {b}\n' for a,b in zip(f,v))
def test(cfg):
    n,m,H,W,v0,A,prepared=cfg
    s=f'{n} {m} 16 {H} {W} {len(f)-1} {v0} {A} {res["w"] if prepared else 0}\n'+base
    raw=subprocess.check_output([exe],input=s,text=True)
    t,e,p,q,x,y,err=map(list,zip(*[map(float,l.split()) for l in raw.splitlines()]))
    assert all(math.isfinite(u) for seq in [t,e,p,q,x,y,err] for u in seq)
    r=dict(cells=n,substeps=m,H=H,W=W,speed=v0,amplitude=A,prepared=prepared,
        dx=x[-1]-x[0],e_drift=max(abs(u/e[0]-1) for u in e),p_abs=max(abs(u-p[0]) for u in p),degree_error=max(abs(u-1) for u in q),constraint=max(err),trace=dict(t=t,E=e,P=p,Q=q,Z=x,readout=y))
    print(cfg,r['dx'],r['degree_error'],r['e_drift'],flush=True)
    return r
def crossings(y):
    roots=[(i+u/(u-v))/16 for i,(u,v) in enumerate(zip(y,y[1:])) if u<0 and v>=0]
    return dict(roots=roots,omega=math.tau*(len(roots)-1)/(roots[-1]-roots[0]))
conditions=[(6,32,8,12,True),(8,48,8,12,True),(12,64,8,12,True),(8,96,8,12,True),(8,48,10,15,True),(8,48,8,12,False)]
cases=[(n,m,H,W,s,a,k) for n,m,H,W,k in conditions for s in (0,.6) for a in (.03,-.03)]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'sk'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('evolve.cpp'),'-o',exe],check=True)
    with ThreadPoolExecutor(4) as pool:runs=list(pool.map(test,cases))
summ=[]
for i,c in enumerate(conditions):
    a,b,d,e=runs[4*i:4*i+4]
    def extract(p,q):
        plus=p['trace']['readout'];minus=q['trace']['readout']
        return crossings([(x-y)/2 for x,y in zip(plus,minus)])
    rest=extract(a,b);moving=extract(d,e)
    rate=moving['omega']/rest['omega']
    print(c,rest,moving,rate)
    summ.append(dict(config=c,rest=rest,moving=moving,rate=rate))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(radial=res,summaries=summ,runs=runs),indent=1)+'\n')
