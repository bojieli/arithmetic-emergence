from pathlib import Path
import sys
sys.path.insert(0,str(Path('../../../round306/clock').resolve()))
from detached import Background
from acquire import *
import io
def pickup(n,c):
    f=Path('../local')
    if (f/(n+'.txt')).exists():return
    assert not list(f.glob('*.part'))
    h=Background('cloudml',3,'clock209'+n)
    blob=base64.encodebytes(gzip.compress(basis(c).encode())).decode()
    cmd="""set -euo pipefail
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
test "$(nvidia-smi -i 3 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt """+str(round(c['m']**3*74/2**20)+1800)+"""
d=$(mktemp)
cat >sim.cu <<'SOURCE'
"""+(f/'clock.cu').read_text()+"""
SOURCE
/usr/local/cuda/bin/nvcc -std=c++17 -O3 -arch=native sim.cu -o sim
base64 -d <<'CELL'|gzip -dc >cell.txt
"""+blob+"""CELL
touch aperture.bin
./sim <<'ARG' >records.txt
"""+' '.join(map(str,sequence(c)))+"""
ARG
echo RECORDS
"""
    buf=io.BytesIO()
    h.run(['ssh','-T','cloudml'],cmd.encode(),buf,True)
    text=buf.getvalue().split(b'\n',1)[1]
    assert len([ln for ln in text.splitlines()if ln.startswith(b'D ')])==451
    assert len([ln for ln in text.splitlines()if ln.startswith(b'L ')])==151
    (f/(n+'.json')).write_text(json.dumps(c,indent=1)+'\n')
    (f/(n+'.txt')).write_bytes(text)
    h.clean()
def launch():
    check()
    assert Path('../local/d4L60shiftp350g32.txt').exists()
    for j in (2,3):
        for n,c in jobs(j).items():
            if c['gamma']:pickup(n,c)
    subprocess.run([sys.executable,'scores.py','direct'],cwd='../local',stdout=subprocess.DEVNULL,check=True)
    for smoke in (True,False):
        for n,c in cases(smoke).items():
            if Path(n+'.bin').exists():continue
            h=Background('cloudml',3,'blind209'+n)
            old=run.__globals__['subprocess']
            run.__globals__['subprocess']=h
            run(n,c)
            h.clean()
            run.__globals__['subprocess']=old
            if not c['velocity']or n.endswith(('p200g32','p350g32','n200g32')):
                key='smoke'if smoke else 'results'
                subprocess.run([sys.executable,'analyze.py',key],stdout=open(key+'.log','w'),check=True)
if __name__=='__main__':launch()
