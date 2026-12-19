from pathlib import Path
import os,math,subprocess,tempfile,json
from concurrent.futures import ThreadPoolExecutor
names=['background','translation','offset','common_width','opposite_width','third']
def run(cfg):
    n,sub,L,mode,eps=cfg
    lines=subprocess.check_output([exe,*map(str,cfg)],text=True).splitlines()
    rows=[list(map(float,l.split())) for l in lines]
    assert len(rows)==73 and all(math.isfinite(x) for r in rows for x in r)
    ref=rows[0];t=[]
    for z in rows:
        r=dict(t=z[0],energy_ratio=z[1]/ref[1],charge_ratio=z[2]/ref[2],translation_check=z[3],Y0=z[4],Y1=z[5],residual=z[6])
        for i,k in enumerate(names):
            j=7+2*i
            r[k]=dict(amplitude=math.sqrt(z[j]/ref[j]),combined=math.sqrt((z[j]+z[j+1])/(ref[j]+ref[j+1])))
        t.append(r)
    print(cfg,[(r['t'],round(r['Y0'],4),round(r['Y1'],4),*[round(r[k]['combined'],4) for k in names[2:]]) for r in t[::24]],flush=True)
    return dict(n=n,sub=sub,L=L,mode=mode,eps=eps,trace=t)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'tangent'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('tangent.cpp'),'-o',exe],check=True)
    configs=[(n,4,44,r,1e-90) for n in (1,2,3) for r in (0,1,2)]
    configs.extend([(4,4,44,2,1e-90),(2,8,44,2,1e-90),(2,4,54,2,1e-90),(2,4,44,2,1e-20)])
    with ThreadPoolExecutor(2) as pool:runs=list(pool.map(run,configs))
    exe=Path(d)/'direct'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('direct.cpp'),'-o',exe],check=True)
    direct=[]
    for n,b in [(3,.2),(4,.2),(4,.1)]:
        lines=subprocess.check_output([exe,str(n),'1','0','2',str(b)],text=True).splitlines()
        traces=[list(map(float,row.split())) for row in lines]
        obs=[[t[0],2*t[11]/b,2*t[21]/b] for t in traces]
        direct.append(dict(h=2/n,b=b,ratios=obs))
        print('direct',n,b,obs[-1],flush=True)
Path(__file__).with_name('results.json').write_text(json.dumps(dict(runs=runs,direct=direct),indent=1)+'\n')
