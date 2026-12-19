import sys,os,io,base64,gzip,struct,time,math
from pathlib import Path
from datetime import datetime,timezone
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'../../round306/clock'))
from detached import *
from ball import basis
from design import config,sequence
def params(d,L,g,A,sgn):
    m=L//5
    c=config(d,L,0.,g,m,22,True,.1)
    step=math.tau/L
    table=[math.exp(-.5*(step/.45)**2*(i*i+j)) if i*i+j<=m*m else 0. for i in range(-m,m+1)for j in range(m*m+1)]
    norm=math.fsum(table[z*(m*m+1)+i*i+j*j]for z in range(2*m+1)for i in range(-m,m+1)for j in range(-m,m+1)if i*i+j*j<=m*m)
    values=sequence(c)+[.4*x/norm for x in table]+[A,sgn]
    return c,' '.join(map(str,values))+'\n'
def mark(d,L,g,A,sgn):return f'd{d}L{L}g{round(g*1000)}a{round(A*100)}'+('p'if sgn>0 else 'n')
def experiment(gpu,d,L,g,A,sgn):
    label=mark(d,L,g,A,sgn)
    dest=here/(label+'.txt')
    if dest.exists():return
    c,values=params(d,L,g,A,sgn)
    assert c['m']<=1080
    require=math.ceil(74*c['m']**3/2**20+1600)
    src=f"""set -euo pipefail
export CUDA_VISIBLE_DEVICES={gpu}
test "$(nvidia-smi -i {gpu} --query-gpu=memory.free --format=csv,noheader,nounits)" -gt {require}
d=$(mktemp)
cat >sim.cu <<'SOURCE'
"""+(here/'collision.cu').read_text()+"""
SOURCE
/usr/local/cuda/bin/nvcc -arch=sm_90 -O3 -std=c++17 sim.cu -o sim
base64 -d <<'CELL'|gzip -dc >cell.txt
"""+base64.encodebytes(gzip.compress(basis(c).encode())).decode()+"""CELL
./sim <<'IN' >records.txt
"""+values+"""IN
echo RECORDS
"""
    h=Background('cloudml2',gpu,'collision346b'+label)
    t=time.time();f=io.BytesIO();print('starting',label,datetime.now(timezone.utc),flush=True)
    h.run(['ssh','-T','cloudml2'],src.encode(),f,True)
    header,content=f.getvalue().split(b'\n',1);_,n,m=header.split();n=int(n)
    text=content[:n].decode();lines=text.splitlines();count=sum(t.startswith('D ')for t in lines)
    assert count==221 or lines[-1].startswith('STOP')
    assert int(m)==count*16*c['m']
    (here/(label+'.bin')).write_bytes(content[n:])
    dest.write_text(text)
    print('done',label,count,lines[-1][:9],round(time.time()-t,2),flush=True)
    h.clean()
def queue(gpu):
    assert gpu in (2,3)
    wait=base/('d8L26boostn200g32.bin'if gpu==2 else 'd8L26shiftp275g32.bin')
    while not wait.exists():time.sleep(5)
    row2=[(.032,0,1),(.032,.5,1),(.032,1.,1),(.30,0,1),(.30,.5,1),(.30,1.,1)]
    row3=[(0.,.5,1),(0.,0.,1),(.032,.5,-1),(.032,1.,-1),(.30,.5,-1),(.30,1.,-1)]
    for d,L in ((2,40),(4,40),(2,60),(4,50)):
        for g,a,s in row2 if gpu==2 else row3:
            if datetime.now(timezone.utc)>=datetime(2026,12,14,6,5,tzinfo=timezone.utc):return
            experiment(gpu,d,L,g,a,s)
if __name__=='__main__':queue(int(sys.argv[1]))
