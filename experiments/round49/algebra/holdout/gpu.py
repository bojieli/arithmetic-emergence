"""Held-out fixed reference readout."""
import tempfile,subprocess,math
from pathlib import Path
root=Path(__file__).resolve().parent
primary=[(7,1,21),(11,2,22),(13,3,26),(17,3,34),(10,2,20),(20,4,20),(11,1,22)]
def path(a,b,p):
    x=z=0
    for leg,n in enumerate((a,b,-a,-b)):
        d=1 if n>0 else -1
        for _ in range(abs(n)):
            if leg%2:z=(z+d*x)%p
            else:x=(x+d)%p
    return z
def domain(p):return range(-(p//2),p-p//2)
def reps(p,r):
    q=p//math.gcd(p,r)
    R={}
    for a in domain(p):
        for b in domain(p):
            R.setdefault(path(a,b,p)%q,(a,b))
    return R
def configs():
    for p,r,m in primary:
        for ratio in ((1.,1.1) if (p,r) in ((11,2),(13,3)) else (1.,)):
            for a,b in reps(p,r).values():yield p,r,m,a,b,ratio
def launch(name,work):
    jobs=''.join(' '.join(map(str,c))+'\n' for c in work)
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
work=$(mktemp -d /tmp/hold49.XXXXXXXX)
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
