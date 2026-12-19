"""Read only completed dispatch outputs. Reduce R957 volume centroids in memory."""
import hashlib,io,shlex,subprocess,sys
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../round1063/compact')
from fetch import src

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def collect(site):
    assert site in ('A','B')
    expected={k:digest(v) for k,v in [('init.py','siteA.py' if site=='A' else 'init.py'),
        ('walk.npz','walkA.npz' if site=='A' else 'walk.npz'),('reduce.py','reduce.py'),('move.cu','move.cu')]}
    script=src+f'expected={expected!r}\n'+'''
from pathlib import Path
import hashlib,io,sys
for name,sha in expected.items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha, name
out={}
for law in ('rest','plus','minus'):
    stem=law+'_p200_.02_720_2'
    txt=Path(stem+'.txt')
    if not txt.exists():continue
    assert len(txt.read_bytes().splitlines())==4326
    vf=Path(stem+'.vol.npy')
    v=np.load(vf,mmap_mode='r')
    assert v.shape==(721,25,241) and np.isfinite(v).all()
    out[law+'_centers']=np.stack([center(v,R,2) for R in (28,36,42)])
    out[law+'_sha']=np.array(hashlib.sha256(vf.read_bytes()).hexdigest())
    for ext in ('txt','npy'):
        out[law+'_'+ext]=np.frombuffer(Path(stem+'.'+ext).read_bytes(),dtype='u1')
buf=io.BytesIO()
np.savez_compressed(buf,**out)
sys.stdout.buffer.write(buf.getvalue())
'''
    cmd='cd /public-tools/r1085'+site+' && OPENBLAS_NUM_THREADS=1 python3 -B -c '+shlex.quote(script)
    raw=subprocess.check_output(['mier-connect','ssh','cloudml2','--',cmd])
    packet=np.load(io.BytesIO(raw),allow_pickle=False)
    dest=Path(site)
    dest.mkdir(exist_ok=True)
    for law in ('rest','plus','minus'):
        if law+'_txt' not in packet:
            print(site,law,'pending')
            continue
        stem=law+'_p200_.02_720_2'
        txt=packet[law+'_txt'].tobytes()
        vec=packet[law+'_npy'].tobytes()
        y=np.load(io.BytesIO(vec),allow_pickle=False)
        assert y.shape==(721,2,125) and np.isfinite(y).all()
        centers=packet[law+'_centers']
        assert centers.shape==(3,721) and np.isfinite(centers).all()
        buf=io.BytesIO()
        np.save(buf,centers)
        sha=(str(packet[law+'_sha'])+'  '+stem+'.vol.npy\n').encode()
        for ext,data in [('centers.npy',buf.getvalue()),('vol.sha256',sha),('npy',vec),('txt',txt)]:
            path=dest/(stem+'.'+ext)
            if path.exists():assert path.read_bytes()==data,path
            else:
                tmp=dest/(path.name+'.part')
                tmp.write_bytes(data)
                tmp.replace(path)
        print(site,law,'complete',sha.decode().strip())
if __name__=='__main__':
    for site in ('A','B'):collect(site)
