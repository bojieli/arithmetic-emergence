import sys
from pathlib import Path
sys.path.insert(0,str(Path("..").resolve()))
from settings import *
from pathlib import Path
import subprocess,time,sys,hashlib
def simulate(records,compile_only=False):
    rows={k:c for k,c in records.items() if not Path(k+'.txt').exists()}
    if not rows and not compile_only:return
    need=max([round(c['m']**3*74/2**20)+1500 for c in rows.values()]+[1])
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
test "$(nvidia-smi -i 3 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt """+str(need)+"""
d=$(mktemp -d /tmp/local209.XXXXXXXX)
trap 'rm -rf "$d"' EXIT
cd "$d"
cat >sim.cu <<'SOURCE'
"""+Path('clock.cu').read_text()+"""
SOURCE
/usr/local/cuda/bin/nvcc -std=c++17 -O3 -arch=native sim.cu -o sim
"""
    if not compile_only:
        from ball import basis
        import base64,gzip
        blob=base64.encodebytes(gzip.compress(basis(next(iter(rows.values()))).encode())).decode()
        cmd+="base64 -d <<'CELL' | gzip -dc >cell.txt\n"+blob+"CELL\n"
    for name,c in rows.items():
        assert not Path(name+'.part').exists() and name.isalnum() and not compile_only
        cmd+="echo BEGIN "+name+"\n./sim <<'DATA'\n"+' '.join(map(str,sequence(c)))+"\nDATA\necho END "+name+"\n"
        Path(name+'.json').write_text(json.dumps(c,indent=1)+'\n')
    start=time.monotonic()
    with subprocess.Popen(['ssh','-T','cloudml','bash -s'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
        proc.stdin.write(cmd);proc.stdin.close()
        f=None
        for line in proc.stdout:
            x=line.split()
            if x[0]=='BEGIN':
                p=Path(x[1]+'.part');f=p.open('x');t=time.monotonic()
            elif x[0]=='END':
                f.close();p.rename(p.with_suffix('.txt'));f=None
                print(x[1],'done',round(time.monotonic()-t,1),round(time.monotonic()-start,1),flush=True)
            else:
                f.write(line)
                if x[0]=='STOP' or x[0]=='D' and int(x[1])%100==0:
                    f.flush();print(p,x[1],round(time.monotonic()-t,1),x[10:14],flush=True)
        if proc.wait():raise RuntimeError('CUDA run failed')
def check():
    for manifest in ('plan.sha256','protocol.sha256'):
        for line in Path(manifest).read_text().splitlines():
            sha,name=line.split();assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha
if __name__=='__main__':
    check()
    for op in sys.argv[1:]:
        mode,j=op[0],int(op[1:])
        for k,c in jobs(j).items():
            if (mode=='z' and not c['gamma']) or (mode=='a' and c['gamma']) or mode=='b':simulate({k:c})
