import math,random,tempfile,subprocess,json
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve().parent
rng=random.Random(3604)

@lru_cache(None)
def fit(n,dt,deg):
    # Even y and odd x near zero, including a fitted y offset.
    def weights(powers,k):
        Z=[[(i/n)**p for i in range(n+1)] for p in powers]
        G=[[sum(x*y for x,y in zip(v,w)) for w in Z]+[float(j==k)] for j,v in enumerate(Z)]
        for i in range(len(G)):
            G[i]=[x/G[i][i] for x in G[i]]
            for j in range(len(G)):
                if j!=i:G[j]=[x-G[j][i]*y for x,y in zip(G[j],G[i])]
        return [sum(a[-1]*v[t] for a,v in zip(G,Z))*math.factorial(powers[k])/(n*dt)**powers[k] for t in range(n+1)]
    return weights(range(1,2*deg,2),0),weights(range(0,2*deg+1,2),1)

def infer(data,h,duration=.25,deg=2,noise=0,cal=0):
    dt=data[1][0]
    n=round(duration/dt)
    odd,even=fit(n,dt,deg)
    def moment(j,w):
        return sum(y[j]*x for y,x in zip(data,w))+(rng.gauss(0,noise*math.hypot(*w)) if noise else 0)
    u,v=moment(1,odd),moment(3,odd)
    if min(abs(u),abs(v))<.02:return None
    I,Q,Vx,Vy=data[0][5:]
    om=Q/I
    if cal:
        om*=1+rng.gauss(0,cal)
        Vx*=1+rng.gauss(0,cal)
        Vy*=1+rng.gauss(0,cal)
    shear=-moment(2,even)/(4*om*Vy*v)
    z=-om*moment(4,even)/u
    # Invert the attenuation on the monotone low-frequency branch.
    lam=z
    for _ in range(20):
        lam=z*math.exp(h*h*(1/(8*Vy)+lam*lam*Vx/2))
        if abs(lam)*h*math.sqrt(Vx)>=1:return None
    return dict(fit=(lam+shear)*6/math.pi,uncorrected=(z+shear)*6/math.pi,
                locked=2*lam*6/math.pi,shear=shear,omega=om)

def suite():
    cases=[]
    for m in (2,4,8):
        for r in range(-5,6):cases.append((m,r,1.,.4,0,1,16,8))
    for prep in (1,2):
        for r in range(-5,6):
            for A in (.5,1.5):
                for v in (-.5,.25):cases.append((4,r,A,v,prep,1,8,8))
    for r in (-5,-1,1,5):cases.append((4,r,1.,.4,3,1,10,8))
    for sig in (1,-1):cases.append((4,sig*3,1.,.4,0,sig,10,8))
    for r in (-3,3):cases.append((4,r,1.,0.,0,1,10,8))
    for m in (4,8):
        for sub in (8,16):cases.append((m,5,1.5,-.5,2,1,10,sub))
    cases=[(*c,0,0,0) for c in cases]
    hold=random.Random(87035)
    for r in range(-5,6):
        for _ in range(6):
            cases.append((8,r,hold.uniform(.5,1.8),hold.choice([-1,1])*hold.uniform(.20,.60),
                          4,hold.choice([-1,1]),7,8,hold.uniform(.45,.95),hold.uniform(-.8,.8),hold.uniform(.7,1.2)))
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'orbit'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'orbit.cpp'),'-o',exe],check=True)
        out=iter(subprocess.check_output([exe],input=''.join(' '.join(map(str,x))+'\n' for x in cases),text=True).splitlines())
    rows=[]
    for m,r,A,v,prep,sig,L,sub,testb,tests,testd in cases:
        data=[list(map(float,next(out).split())) for _ in range(m*sub+1)]
        rows.append(dict(m=m,r=r,A=A,v=v,prep=prep,sig=sig,L=L,sub=sub,testb=testb,tests=tests,testd=testd,data=data))
    return rows

def process(rows):
    for r in rows:
        r['target']=0 if r['prep']==3 else r['r']
        r['estimate']=infer(r['data'],1/r['m'])
    groups={**{'baseline'+str(m):[r for r in rows if r['L']==16 and r['m']==m] for m in (2,4,8)},
        'varied':[r for r in rows if r['L']==8],'off':[r for r in rows if r['prep']==3],
        'holdout':[r for r in rows if r['prep']==4]}
    summary={}
    for name,group in groups.items():
        stats={}
        for T,d in [(.25,2),(.5,2),(.5,3),(.75,3),(1.,3)]:
            scores=[]
            for r in group:
                est=infer(r['data'],1/r['m'],T,d)
                scores.append([abs(est[k]-r['target']) if est else None for k in ('fit','uncorrected','locked')])
            stats[f'T{T}_d{d}']={field:dict(hits=sum(val is not None and val<.5 for val in x),
                abstain=x.count(None),worst=max(val for val in x if val is not None))
                for field,x in zip(('fit','uncorrected','locked'),zip(*scores))}
        stats['count']=len(group)
        summary[name]=stats
        print(name,stats['T0.25_d2'])
    assert all(info['T0.25_d2']['fit']['hits']==info['count'] for info in summary.values())
    for name in ('varied','holdout'):
        group=groups[name]
        runs=[]
        for T,d in ((.25,2),(.75,3)):
            for sd,cal in ((1.e-6,0),(1.e-5,0),(1.e-4,0),(1.e-3,0),(1.e-5,.01)):
                correct=abstain=0
                for r in group:
                    for _ in range(100):
                        z=infer(r['data'],1/r['m'],T,d,sd,cal)
                        if z is None:abstain+=1
                        elif round(z['fit'])==r['target']:correct+=1
                runs.append(dict(duration=T,degree=d,noise=sd,calibration=cal,correct=correct,
                                 abstain=abstain,total=100*len(group)))
        summary[name]['noise']=runs
        print(name,[(x['duration'],x['noise'],x['correct']) for x in runs])
    conj=[r for r in rows if r['L']==10 and r['v']==.4 and r['prep']==0]
    conjugate_error=max(abs(x-(-y if i==6 else y)) for u,v in zip(conj[0]['data'],conj[1]['data'])
                         for i,(x,y) in enumerate(zip(u,v)))
    assert conjugate_error<1.e-12 and abs(conj[0]['estimate']['fit']+conj[1]['estimate']['fit'])<1e-10
    assert all(r['estimate'] is None for r in rows if r['v']==0)
    print('conjugate error',conjugate_error)
    print('time refinement',[(x['m'],x['sub'],x['estimate']['fit']) for x in rows if x['L']==10 and x['prep']==2])
    return dict(summary=summary,conjugate_error=conjugate_error,rows=rows)

if __name__=='__main__':
    result=process(suite())
    (root/'results.json').write_text(json.dumps(result,indent=1)+'\n')
