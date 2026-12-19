from analyze import *
from refine import small
from ball import basis
from datetime import datetime,timezone
import os,time,hashlib,gzip,base64,subprocess
def left():
    return (datetime(2026,12,14,5,25,tzinfo=timezone.utc)-datetime.now(timezone.utc)).total_seconds()
def check():
    for file in ('plan.sha256','source.sha256'):
        for line in Path(file).read_text().splitlines():
            key,path=line.split()
            assert sha256(Path(path).read_bytes()).hexdigest()==key
def run(name,c):
    if Path(name+'.bin').exists():return
    require=round(c['m']**3*74/2**20)+1800
    if left()<900:raise SystemExit('time guard')
    work=Path(name+'.part')
    assert not work.exists()
    Path(name+'.json').write_text(json.dumps(c,indent=1)+'\n')
    print(name,'start UTC',datetime.now(timezone.utc).isoformat(),'seconds left',left(),flush=True)
    encoded=base64.encodebytes(gzip.compress(basis(c).encode())).decode()
    cmd="""set -euo pipefail
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
test "$(nvidia-smi -i 3 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt """+str(require)+"""
d=$(mktemp -d /tmp/blind209.XXXXXXXX)
trap 'rm -rf "$d"' EXIT
cd "$d"
cat >sim.cu <<'SOURCE'
"""+Path('clock.cu').read_text()+"""
SOURCE
/usr/local/cuda/bin/nvcc -std=c++17 -O3 -arch=native sim.cu -o sim
base64 -d <<'CELL'|gzip -dc >cell.txt
"""+encoded+"""CELL
./sim <<'INPUT' |tee records.txt |awk '($1=="STOP" || $2%100==0){print $1,$2,$11;fflush()}' >&2
"""+' '.join(map(str,sequence(c)))+"""
INPUT
echo RECORDS "$(wc -c <records.txt)" "$(wc -c <aperture.bin)"
cat records.txt aperture.bin
"""
    start=time.monotonic()
    with work.open('xb')as fd:
        subprocess.run(['ssh','-T','cloudml','bash -s'],input=cmd.encode(),stdout=fd,check=True)
    with work.open('rb')as fd:
        mark,a,b=fd.readline().split()
        assert mark==b'RECORDS'
        text=fd.read(int(a));binary=fd.read()
        assert len(binary)==int(b) and b'STOP'not in text
    Path(name+'.txt').write_bytes(text)
    skip=work.with_suffix('.tmp');skip.write_bytes(binary)
    rows=decode_file(skip,c['h'])
    print(name,'checks',origin_weights(c,name,rows),'seconds',time.monotonic()-start,flush=True)
    skip.rename(Path(name+'.bin'))
    work.unlink()
def wait_for_local(pid):
    while left()>300:
        try:os.kill(pid,0)
        except ProcessLookupError:break
        time.sleep(12)
    assert not list(Path('../local').glob('*.part'))
    for n in small(4):assert Path('../local/'+n+'.txt').exists()
    missing=[n for j in (0,1,2,3)for n,c in jobs(j).items()if c['gamma']and not Path('../local/'+n+'.txt').exists()]
    if missing:
        print('finishing',missing,flush=True)
        for j in range(4):
            if left()<1600:raise SystemExit('time guard')
            subprocess.run([sys.executable,'send.py',f'a{j}'],cwd='../local',check=True)
        subprocess.run([sys.executable,'scores.py','direct'],cwd='../local',stdout=subprocess.DEVNULL,check=True)
if __name__=='__main__':
    check()
    if len(sys.argv)>1:wait_for_local(int(sys.argv[1]))
    for smoke in (True,False):
        for n,c in cases(smoke).items():
            run(n,c)
            if not c['velocity']or n.endswith(('p200g32','p350g32','n200g32')):
                key='smoke'if smoke else 'results'
                subprocess.run([sys.executable,'analyze.py',key],stdout=open(key+'.log','w'),check=True)
