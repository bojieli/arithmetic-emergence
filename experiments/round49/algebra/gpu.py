"""Run the supplied workload on cloudml device 3 only. No remote files retained."""
import subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
from itertools import product
pairs=list(product(range(-2,3),repeat=2))
def word(x,a,b,kind):
    z=0
    for axis,amount in enumerate((a,b,-a,-b)):
        d=1 if amount>0 else -1
        for _ in range(abs(amount)):
            if axis%2:z=(z+d*(x%2 if kind==2 else x*kind))%5
            else:x=(x+d)%20
    return z
def representatives(kind):
    unique={}
    for a,b in pairs:
        code=tuple(word(x,a,b,kind) for x in range(20))
        unique.setdefault(code,(a,b))
        yield (a,b),unique[code]
def configs():
    for kind in (1,0,2,-1):
        for v in (.4,0.):
            for ratio,d in ([(1,20),(1.01,20),(1.1,20),(1,40)] if kind==1 else [(1,20)]):
                for pair,rep in representatives(kind):
                    if pair==rep:yield kind,*rep,v,ratio,d
def launch(name,work):
    jobs=''.join(' '.join(map(str,c))+'\n' for c in work)
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
work=$(mktemp -d /tmp/algebra49.XXXXXXXX)
trap 'rm -rf "$work"' EXIT
cd "$work"
cat > wave.cu <<'SOURCE'
"""+(root/'wave.cu').read_text()+"""
SOURCE
/usr/local/cuda/bin/nvcc -O3 -arch=sm_90 -std=c++17 wave.cu -o wave
./wave <<'JOBS'
"""+jobs+"""JOBS
"""
    with tempfile.TemporaryDirectory(dir=root) as d:
        output=Path(d)/name
        with output.open('w') as out:
            subprocess.run(['ssh','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml','bash -s'],input=cmd,text=True,stdout=out,check=True)
        output.replace(root/name)
if __name__=='__main__':launch('samples.txt',configs())
