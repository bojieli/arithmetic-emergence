"""Read finished R1082 pairs only. Never copy an in-progress record."""
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
import subprocess, hashlib, sys, numpy as np

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def manifest():
    todo={}
    for row in Path('dispatch.log').read_text().splitlines():
        if row in ('cloudml','cloudml2','cloudml3'):
            host=row
            todo[host]=[]
        else:
            gpu,pid,law,tag,dt=row.split()
            assert law in ('high','rest') and tag in ('l200','m200','p200') and dt in ('.01','.02')
            assert gpu.isdigit() and pid.isdigit()
            todo[host].append((gpu,pid,law,tag,dt))
    assert sorted((law,tag,dt) for jobs in todo.values() for gpu,pid,law,tag,dt in jobs)==sorted((law,tag,dt)for law in ['high','rest']for tag,dt in [('l200','.02'),('m200','.02'),('p200','.02'),('m200','.01')])
    return todo
def stem(q,dt,law):
    T=1920 if law=='high' else 1940
    return Path('dt'+dt[-2:])/f'{law}_{q}200_.04_{T}_2'
def verify(prefix,T):
    z=np.load(str(prefix)+'.npy',allow_pickle=False)
    assert z.shape==(T+1,2,125) and z.dtype==np.float64 and np.isfinite(z).all()
    d=np.loadtxt(str(prefix)+'.txt').reshape(T+1,2,3,10)
    assert np.isfinite(d).all()
    assert (d[:,:,:,0]==np.arange(T+1)[:,None,None]).all()
    assert (d[:,:,:,1]==np.arange(2)[None,:,None]).all()
    assert (d[:,:,:,2]==[28,36,42]).all()
    f=z[:,1].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)
    p=np.r_[0,np.angle((f[1:]*f[:-1].conj()).sum(1))].cumsum()
    assert max(abs(p-d[:,0,1,6]))<1e-8
    return z[:,1],d[:,0]
def ssh(host,cmd):
    assert host in ('cloudml','cloudml2','cloudml3')
    p=subprocess.run(['mier-connect','ssh',host,'--','cd /public-tools/r1082 && '+cmd],check=True,capture_output=True,timeout=120)
    return p.stdout
def install(host,prefix,law,job):
    name=prefix.name
    root=prefix.parent
    root.mkdir(exist_ok=True)
    stamp=Path(str(prefix)+'.sha256')
    # Fetch separately to avoid extracting anything other than the two requested names.
    with TemporaryDirectory(dir=root) as tmp:
        files=[name+ext for ext in ['.npy','.txt']]
        tmp=Path(tmp)
        for f in files:
            (tmp/f).write_bytes(ssh(host,f'cat {f}'))
        lines=ssh(host,'sha256sum '+' '.join(files)).decode().splitlines()
        assert lines==[digest(tmp/f)+'  '+f for f in files]
        verify(tmp/name,1920 if law=='high' else 1940)
        for f in files:
            target=root/f
            if target.exists():assert digest(target)==digest(tmp/f)
            else:(tmp/f).replace(target)
        meta=tmp/'stamp'
        meta.write_text(host+' '+' '.join(job)+'\n'+'\n'.join(lines)+'\n')
        meta.replace(stamp)
def local(q,dt,law):
    prefix=stem(q,dt,law)
    stamp=Path(str(prefix)+'.sha256')
    if not stamp.exists():return None
    first,*rest=stamp.read_text().splitlines()
    host,*job=first.split()
    assert tuple(job) in manifest()[host] and tuple(job[-3:])==(law,q+'200',dt)
    for i,ext in enumerate(['.npy','.txt']):
        f=Path(str(prefix)+ext)
        assert rest[i]==digest(f)+'  '+f.name
    return prefix
def inspect(task):
    host,jobs=task
    lines=ssh(host,'cat pids && sha256sum init.py reduce.py move.cu worker.sh lane.sh run.sh').decode().splitlines()
    assert lines[:len(jobs)]==[' '.join(x) for x in jobs]
    assert lines[len(jobs):]==[digest(f)+'  '+f for f in ['init.py','reduce.py','move.cu','worker.sh','lane.sh','run.sh']]
    out=[]
    for job in jobs:
        gpu,pid,law,tag,dt=job
        p=stem(tag[0],dt,law)
        b=p.name
        if local(tag[0],dt,law):status='verified local'
        else:
            check=f'if test -s {b}.txt && test -s {b}.npy && grep -qx DONE gpu{gpu}.log; then echo done; elif test -f {b}.tmp; then wc -l < {b}.tmp; else echo missing; fi; tail -n 3 gpu{gpu}.log'
            first,*log=ssh(host,check).decode().splitlines()
            if first=='done':
                install(host,p,law,job)
                status='installed and verified'
            else:
                status=f'at least {int(first)//6} complete frames' if first.isdigit() else first
                if log:status+=' log '+' '.join(log)
        out.append(f'{host} GPU{gpu} {p} {status}')
    return out
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        for result in pool.map(inspect,manifest().items()):
            print(*result,sep='\n',flush=True)
