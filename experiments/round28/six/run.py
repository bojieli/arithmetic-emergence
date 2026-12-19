from pathlib import Path
import subprocess,tempfile,math,random,os,json
def jobs(a,b,c,phase,A,p,d,g,end,block):
    for j in range(3):
        for k in range(2):
            x,y,z=[phi+math.tau*j/3 for phi in phase]
            yield [p,d,a,b,c,(a+b if block else 0),round(d*end),round(d*end),A,x+k*math.pi,y,z,g,g,g,g]
def run(A=.45,p=48,d=32,g=.5,end=22.25,block=False,rep=4):
    rng=random.Random(7199)
    triples=[(a,b,c) for _ in range(rep) for a in range(1,6) for b in range(a+1,6) for c in range(1,6)]
    batch=[z for a,b,c in triples for z in jobs(a,b,c,[rng.random()*math.tau for _ in range(3)],A,p,d,g,end,block)]
    raw=subprocess.check_output([exe],input=''.join(' '.join(map(str,x))+'\n' for x in batch),text=True)
    spectra=[]
    for line in raw.splitlines()[1::2]:
        t,*r=map(float,line.split())
        spectra.append([complex(a,b) for a,b in zip(r[::2],r[1::2])])
    assert len(spectra)==6*len(triples)
    out=[]
    for m in [1,2,6]:
        full=0;fold=0;hits=0;amps=[];rank=[];entries=[]
        for i,t in enumerate(triples):
            z=[abs(sum(((-1)**j)*v for j,v in enumerate(col))/m) for col in zip(*spectra[6*i:6*i+m])]
            pick=max(range(3,15),key=z.__getitem__)
            goal=sum(t); best=max(range(p),key=z.__getitem__); full+=best==goal;fold+=min(best,p-best)==goal; hits+=pick==goal
            amps.append(z[goal]);rank.append(z[goal]/max(x for k,x in enumerate(z) if 3<=k<=14 and k!=goal))
            entries.append([*t,pick,z[goal],max(z[3:15]),rank[-1]])
        out.append(dict(A=A,p=p,d=d,g=g,end=end,block=block,m=m,full=full,folded=fold,total=len(triples),hits=hits,median=sorted(amps)[len(amps)//2],minimum=min(amps),ratio=sorted(rank)[len(rank)//2],entries=entries))
    print(A,p,end,block,[(x['hits'],x['full'],x['folded'],round(x['ratio'],3)) for x in out],flush=True)
    return out
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'solver'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','solver.cpp','-o',exe],check=True)
    rows=run()+run(end=1)+run(A=.1,end=1)+run(A=.1,end=1,block=True)+run(A=.1,end=1,p=96,d=64)+run(A=.1,end=4)+run(A=.1,end=8)+run(A=.45,end=1,block=True)+run(A=.45,end=1,p=96,d=64)
Path('results.json').write_text(json.dumps(rows,indent=1)+'\n')
