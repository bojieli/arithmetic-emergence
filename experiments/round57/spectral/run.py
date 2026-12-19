"""Continuum radial Floquet surrogate. CPU only. Reads existing records, never launches a field simulation."""
import json, math, subprocess,tempfile,hashlib
from pathlib import Path
home=Path(__file__).resolve().parent
def simulate(cfg):
    lines=subprocess.check_output([exe],input=' '.join(map(str,cfg))+'\n',text=True).splitlines()
    out=dict(config=cfg,modes={},predictions={})
    for row in lines:
        key,*a=row.split()
        x=list(map(float,a))
        if key=='period':out.update(period=x[0],mean=x[1])
        if key=='mode':out['modes'][int(x[0])]=x[1:]
        if key=='verify':
            out.update(determinant_error=x[0],max_growth=x[1],low_growth=x[2])
            assert x[0]<1e-9
        if key=='weight':
            out['predictions'][int(x[0]),int(x[1])]=dict(ground=x[2],retained=x[3],stiffness=x[4],readings={})
        if key=='read':out['predictions'][int(x[0]),int(x[1])]['readings'][int(x[2])]=x[3:]
    return out
def coef(R,N):
    x=.1*R*R
    c=[math.erf(math.sqrt(x))-2*math.sqrt(x/math.pi)*math.exp(-x)]
    u,v,h=0,1,1
    for n in range(1,N):
        h*=1+.5/n
        c.append(2*x**1.5*math.exp(-x)*v/(math.sqrt(math.pi*h)*n))
        u,v=v,((2*n+.5-x)*v-(n+.5)*u)/n
    return c
def readings(path,R):
    rows={}
    for line in path.read_text().splitlines():
        if line.startswith('E '):continue
        data=list(map(float,line.split()))
        if data[3]!=0 or data[4]!=R or any(data[5:8]):continue
        if not data[8]:base=data[17]
        rows[int(data[8])]=[data[19]/data[17],data[17]/base,data[19]/base]
    return rows
def score(pred,obs):
    T=sorted(set(obs)&set(pred))
    n=len(T)
    return dict(n=n,rms=[math.sqrt(sum((pred[t][j]-obs[t][j])**2 for t in T)/n) for j in range(3)],
        agreement=sum((pred[t][0]>=.5)==(obs[t][0]>=.5) for t in T),
        below_obs=[t for t in T if obs[t][0]<.5],below_pred=[t for t in T if pred[t][0]<.5],
        min_obs=min(obs[t][0] for t in T),min_pred=min(pred[t][0] for t in T))
def main():
    for row in (home/'protocol.sha256').read_text().splitlines():
        h,k=row.split();assert hashlib.sha256((home/k).read_bytes()).hexdigest()==h
    main=simulate([11,4096,400,.35,0])
    pred=main['predictions'][4,11]['readings']
    for line in (home/'predicted.txt').read_text().splitlines():
        _,_,_,t,*z=line.split()
        assert max(abs(x-float(y)) for x,y in zip(pred[int(t)],z))<1.e-9
    tests=dict(primary=main,average=simulate([11,4096,400,.35,1]),rest=simulate([11,4096,400,0,0]),
               high=simulate([1601,2048,400,.35,0]),fine=simulate([1601,8192,800,.35,0]))
    for name,sim in tests.items():
        print(name,sim['period'],sim['mean'],sim['determinant_error'],sim['max_growth'])
    for R in [2,4,5,6,8]:
        vals=coef(R,1601)
        assert abs(sum(x*x for x in vals)/vals[0]-tests['fine']['predictions'][R,1601]['retained'])<1.e-11
        print('R',R,'ground',vals[0])
    compare=[]
    for q,R,ext in [('write',2,0),('work',4,1),('window',5,1),('window',6,1),('work',8,1),('contiguous',4,1)]:
        for d in range(3):
            folder=home.parents[1]/'round56'/q if q in ('write','window') else home.parent/q
            path=folder/f'axis{d}_extended{ext}.txt'
            if not path.is_file() and q=='contiguous':continue
            obs=readings(path,R)
            scores={name:score(sim['predictions'][R,11]['readings'],obs) for name,sim in tests.items() if name in ('primary','average','rest')}
            control={N:score(tests['fine']['predictions'][R,N]['readings'],obs) for N in [1,2,4,11,26,101,401,1601]}
            late=score(pred,{t:v for t,v in obs.items() if t>=96}) if q=='contiguous' else {}
            print(q,R,d,[(key,round(s['rms'][0],4),round(s['rms'][1],4),s['agreement']) for key,s in scores.items()],late)
            compare.append(dict(source=q,axis=d,radius=R,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),observed=obs,scores=scores,sparse_cutoffs=control,late=late))
    delta=max(abs(main['predictions'][R,11]['readings'][t][0]-tests['fine']['predictions'][R,11]['readings'][t][0]) for R in (2,4,5,6,8) for t in range(0,121,12))
    print('delta',delta)
    for sim in tests.values():sim['predictions']={f'{R}_{N}':r for (R,N),r in sim['predictions'].items()}
    return dict(sweep=tests,compare=compare,refinement=delta,coefficients={r:coef(r,101) for r in (2,4,5,6,8)})
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:
        exe=str(Path(td)/'modes')
        subprocess.run(['c++','-O3','-std=c++17',str(home/'modes.cpp'),'-o',exe],check=True)
        record=main()
    (home/'results.json').write_text(json.dumps(record,indent=1)+'\n')
