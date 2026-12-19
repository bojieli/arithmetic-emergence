import subprocess,tempfile,json,math,gzip,random,struct
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path.cwd()
rng=random.Random(144)
jobs=[('cal',a,b,0,0,0)for a,b in [(-1,-1),(0,-1)]+[(-1,k)for k in range(5)]]
jobs+=[('sym',a,1,-a,0,a+1)for a in range(5)]
jobs+=[('conventional',2,b,0,rng.randrange(4800),0) for b in range(5)]
jobs+=[('unknown',a,b,rng.random()*5,rng.randrange(4800),0)for a in range(5)for b in range(5)]
def trial(job):
    tag,a,b,phase,offset,save=job
    raw=subprocess.check_output([exe],cwd=tmp,input=f'8 1 {a} {b} 1 .001 120 .15 1.5 {phase} 1 {offset} {save}\n',text=True)
    data=[list(map(float,x.split())) for x in raw.splitlines()]
    assert len(data)==160 and all(len(x)==36 for x in data)
    print(job,flush=True)
    return [job,data]
def snapshot(a,t):
    return [complex(*v) for v in struct.iter_unpack('dd',Path(tmp,f'{a+1}-{t}.bin').read_bytes())]
def symmetry():
    out=[]
    for t in (40,50):
        ref=snapshot(0,t)
        M=max(map(abs,ref))
        for a in range(1,5):
            cur=snapshot(a,t)
            corr=[complex(math.cos(-4*math.pi*a*y/5),math.sin(-4*math.pi*a*y/5)) for y in range(5)]
            err=max(abs(cur[w*25+((x+a)%5)*5+y]-corr[y]*ref[25*w+5*x+y]) for w in range(4800) for x in range(5)for y in range(5))
            out.append((t,a,M,err,err/M))
    Path('symmetry.json').write_text(json.dumps(out,indent=1))
with tempfile.TemporaryDirectory()as tmp:
    exe=Path(tmp)/'wave'
    subprocess.run(['c++','-O3','-ffp-contract=off','-std=c++17','wave.cpp','-o',exe],check=True)
    with ThreadPoolExecutor(4)as pool:
        for i,z in enumerate(pool.map(trial,jobs)):
            Path(f'run{i:02}.gz').write_bytes(gzip.compress(json.dumps(z).encode(),mtime=0))
            if i==11:symmetry()
    from mark import marks
    marks(tmp)
