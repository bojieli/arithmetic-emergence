import cmath,math,random,subprocess,tempfile,json
from pathlib import Path
def decode(start,stop,mode,threshold):
    phase=stop[16]/abs(stop[16])
    def score(k):
        if abs(start[16+k])>.03:return 0.
        p=stop[16+k]/phase
        q=(stop[16-k]/phase).conjugate()
        return abs([p,p-q,p+q][mode])
    best=max(range(1,17),key=score)
    return best if score(best)>threshold else 0
def run(n,steps,alpha,eps):
    rng=random.Random(94281)
    data={}
    trials=24
    for rep in range(trials):
        inp=''.join(f'{rng.random()*math.tau} {rng.random()*math.tau}\n' for j in range(28))
        raw=subprocess.check_output([exe,str(n),str(steps),'1',str(eps),str(alpha),'1'],input=inp,text=True)
        for line in raw.splitlines():
            a,b,i,j,t,*u=map(float,line.split())
            v=[complex(x,y) for x,y in zip(u[::2],u[1::2])]
            if t==0:start=v
            else:data.setdefault(t/4,[]).append((a+b,start,v))
    rows=[]
    for t,obs in data.items():
        for sd in [0,1e-6,1e-5]:
            hits=[0]*3;abstain=[0]*3
            for target,start,v in obs:
                def noisy(z):return [x+complex(rng.gauss(0,sd),rng.gauss(0,sd)) for x in z]
                x,y=noisy(start),noisy(v)
                for mode in range(3):
                    pred=decode(x,y,mode,max(1e-9,6*sd))
                    hits[mode]+=pred==target
                    abstain[mode]+=pred==0
            rows.append(dict(n=n,steps=steps,alpha=alpha,eps=eps,t=t,N=len(obs),sd=sd,hits=hits,abstain=abstain))
            if n==96 and alpha==.1 and eps==.1:print(t,sd,hits,abstain,flush=True)
    return rows
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'field'
    subprocess.run(['c++','-std=c++17','-O3','field.cpp','-o',exe],check=True)
    rows=run(96,16,.1,.1)+run(192,32,.1,.1)+run(96,16,0,.1)+run(96,16,.1,.05)
Path('results.json').write_text(json.dumps(rows,indent=1)+'\n')
