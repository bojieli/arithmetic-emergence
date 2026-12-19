from pathlib import Path
import math,cmath,random,json,subprocess,tempfile,os
def batch(n=96,steps=16,m=3,eps=.1,alpha=.1,seed=1):
    args=[n,steps,m,eps,alpha,seed]
    raw=subprocess.check_output([exe,*map(str,args)],text=True)
    data={t:{} for t in [1,2,4,8]}
    for line in raw.splitlines():
        a,b,i,j,t,*v=line.split()
        z=[complex(float(x),float(y)) for x,y in zip(v[::2],v[1::2])]
        data[int(t)].setdefault((int(a),int(b)),[]).append((int(i),int(j),z))
    results=[]
    for t,D in data.items():
        for how in ('single','cycle'):
            spectra=[]
            for (a,b),v in D.items():
                if how=='single':z=v[0][2]
                else:z=[sum(x[k]*cmath.exp(-2j*math.pi*(i+j)/m) for i,j,x in v)/(m*m) for k in range(17)]
                spectra.append((a,b,z))
            rng=random.Random(19837)
            def identify(z):return max(range(1,17),key=lambda k:abs(z[k]))
            sig=[abs(z[a+b]) for a,b,z in spectra]
            wrong=[(a,b,identify(z)) for a,b,z in spectra if identify(z)!=a+b]
            record=dict(cfg=args,t=t/4,method=how,weak=min(sig),strong=max(sig),misses=wrong,correct=36-len(wrong),noise=[])
            if args==[96,16,3,.1,.1,1]:
                for sd in [1e-5,1e-4,1e-3]:
                    count=0
                    for a,b,z in spectra:
                        for _ in range(100):
                            y=[x+complex(rng.gauss(0,sd),rng.gauss(0,sd))/m for x in z]
                            count+=identify(y)==a+b
                    record['noise'].append([sd,count,3600])
            if how=='cycle':print(args,t,record['correct'],min(sig),max(sig),record['noise'])
            results.append(record)
    return results
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'field'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','field.cpp','-o',exe],check=True)
    rows=batch()+batch(96,32)+batch(192,32)+batch(m=4)+batch(alpha=0)+batch(seed=0)+batch(eps=.05)+batch(eps=.2)
assert max(x['strong'] for x in rows if x['cfg'][4]==0 and x['method']=='cycle')<1e-10
Path('results.json').write_text(json.dumps(rows,indent=1)+'\n')
