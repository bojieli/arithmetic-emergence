"""Fetch only completed center observations from the pre-existing R1077–79 jobs."""
import numpy as np,os,io,subprocess,tarfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time
root=Path(__file__).resolve().parents[2]
def remote(host,s,**kw):
 return subprocess.check_output(['mier-connect','ssh',f'cloudml{host}','--',s],timeout=60,**kw)
def work(host):
 lines=[]
 def job(n,g,d,q,dt,folder=''):
    if n==1077:base=root/'round1077/midpoint'
    elif n==1078 or (d==200 and q=='l'):base=root/'round1078/width'
    else:base=root/'round1079/scan'
    dest=base/('fine80' if d==80 and dt=='.01' else f'd{d}')
    for law,T in ([('rest',980),('high',960)] if (n==1077 or n==1078 and d==60) else [('high',960)]):
        f=f'{law}_{q}200_.04_{T}_2'
        prefix=f'{host} {n} {g} {d} {dt} {f}'
        if all((dest/(f+ext)).is_file() for ext in ['.npy','.txt']):
            lines.append(prefix+' archived');continue
        src=f'/public-tools/r{n}'+folder
        state=remote(host,f'cd {src} && if test -s {f}.txt && test -s {f}.npy; then echo ready; elif test -e {f}.tmp; then wc -l <{f}.tmp;else echo waiting;fi').decode().strip()
        if state!='ready':
            if state.isdigit():state=f'{int(state)//6}/{T+1}'
            lines.append(prefix+' '+state);continue
        buf=remote(host,f'cd {src} && tar cf - {f}.npy {f}.txt')
        with tarfile.open(fileobj=io.BytesIO(buf),mode='r:') as t:
            chunks={ext:t.extractfile(f+ext).read() for ext in ['.npy','.txt']}
        a=np.load(io.BytesIO(chunks['.npy']))
        txt=np.loadtxt(io.BytesIO(chunks['.txt']))
        assert np.isfinite(a).all() and np.isfinite(txt).all()
        assert a.shape==(T+1,2,125) and txt.shape==((T+1)*6,10)
        assert np.array_equal(txt[:,0],np.repeat(np.arange(T+1),6))
        dest.mkdir(exist_ok=True)
        for ext,chunk in chunks.items():
            p=dest/(f+ext)
            if p.exists():assert p.read_bytes()==chunk
            else:
                tmp=p.with_suffix(ext+'.part')
                tmp.write_bytes(chunk);os.replace(tmp,p)
        lines.append(prefix+' downloaded')
 if host==3:job(1077,5,120,'m','.01')
 if host==2:job(1078,0,60,'l','.01')
 for n in ('1079','1079b'):
  pids=remote(host,'cat /public-tools/r'+n+'/pids').decode().splitlines()
  for line in pids:
    g,d,q,dt,pid=line.split()
    assert g in '01234567' and d in ['80','100','140','160','200'] and q in ['l200','m200','p200'] and dt in ['.01','.02']
    job(n,g,int(d),q[0],dt,'/'+g)
 return lines
if __name__=='__main__':
 print(time.strftime('%Y-%m-%d %H:%M:%S %Z'))
 with ThreadPoolExecutor(2) as pool:rows=sum(pool.map(work,[2,3]),[])
 assert len(rows)==19 and len(set((x.split()[3],x.split()[4],x.split()[5]) for x in rows))==19
 print('\n'.join(rows))
