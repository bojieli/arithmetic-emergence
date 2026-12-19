from pathlib import Path
import json,math as m,tempfile,subprocess,os
from concurrent.futures import ThreadPoolExecutor
def fit(y):
    return sum((i-8)*a for i,a in enumerate(y))/408
def test(cfg):
    n,r,sub,pad,v,axis=cfg
    s=subprocess.check_output([exe,*map(str,cfg)],text=True)
    times,x,y,z,phase,amp,rms,E,Q,inside,intensity,peak=map(list,zip(*[map(float,l.split()) for l in s.splitlines()]))
    angle=[0.]
    for a,b in zip(phase,phase[1:]):
        u=m.remainder(b-a,m.tau)
        assert 0<u<m.pi
        angle.append(angle[-1]+u)
    mass2=1.3+4*n**4*m.sin(m.pi*r/(12*n*n))**2
    Ep=(mass2+.05)*(m.pi/.1)**1.5/m.sqrt(1-v*v)
    vel=(fit(x)+fit(y))/m.sqrt(2) if axis else fit(x)
    out=dict(n=n,p=12*n*n,r=r,sub=sub,pad=pad,v=v,axis=axis,omega=fit(angle),rest_theory=m.sqrt(mass2),velocity=vel,
          displacement=m.hypot(x[-1]-x[0],y[-1]-y[0]),E_theory=Ep,drift=max(abs(a/E[0]-1) for a in E),
          charge_drift=max(abs(a/Q[0]-1) for a in Q),trace=dict(t=times,x=x,y=y,z=z,phase=angle,amplitude=amp,rms=rms,energy=E,charge=Q,inside=inside,intensity=intensity,peak=peak))
    print(cfg,out['omega'],vel,min(inside),E[0]/Ep-1,out['drift'],flush=True)
    return out
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'gaussian'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('gaussian.cpp'),'-o',exe],check=True)
    cases=[(n,r,8,0,v,0) for n in [1,2,4] for r in [0,1,3] for v in [0,.4]]
    cases+=[(2,r,8,0,-.4,0) for r in [0,1,3]]
    cases+=[(2,3,sub,pad,s,axis) for sub,pad,axis in [(16,0,0),(8,4,0),(8,4,1)] for s in ([.4] if axis else [0,.4])]
    with ThreadPoolExecutor(4) as pool:runs=list(pool.map(test,cases))
for row in runs:
    rest=next(x for x in runs if x['n']==row['n'] and x['r']==row['r'] and x["sub"]==row["sub"] and x["pad"]==row["pad"] and x["v"]==0)
    row['rate']=row['omega']/rest['omega']
    row['reference']=m.sqrt(1-row['velocity']**2)
    print(row['n'],row['r'],row['v'],row['rate'],row['reference'],row['rate']-row['reference'])
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=1)+'\n')
