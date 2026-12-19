import subprocess,tempfile,sys
from pathlib import Path
def launch(source,work):
    command="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
test "$(nvidia-smi -i 3 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 24000
d=$(mktemp -d /tmp/origin100.XXXXXXXX)
trap 'rm -rf "$d"' EXIT
cd "$d"
cat >sim.cu <<'SOURCE'
"""+Path(source).read_text()+"""
SOURCE
/usr/local/cuda/bin/nvcc -arch=native -O3 sim.cu -o sim
"""
    for name,args,length in work:command+='echo '+name+' >&2\n./sim '+args+'\n'
    with tempfile.TemporaryDirectory(dir='.') as tmp:
        stream=Path(tmp)/'stream'
        with stream.open('wb') as f:
            subprocess.run(['ssh','-o','BatchMode=yes','cloudml','bash -s'],input=command.encode(),stdout=f,check=True)
        assert stream.stat().st_size==sum(w[2] for w in work)
        with stream.open('rb') as f:
            for name,args,length in work:
                data=f.read(length);assert len(data)==length
                Path(name).write_bytes(data)
from calcases import calibrations
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','cal.sha256'],check=True)
    for m in (100,120,140,400):
        p=Path(f'box{m}.cu')
        p.write_text(f'#define BOX {m}\n'+Path('cal.cu').read_text())
        try:
            launch(p,[(f'c{i}.bin',' '.join(map(str,r)),36*3*(5*r[1]+5)*8) for i,r in enumerate(calibrations()) if r[0]==m])
        finally:p.unlink()
