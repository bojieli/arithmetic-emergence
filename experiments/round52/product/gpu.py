"""Single-device CUDA launch on authorized remote host."""
import tempfile,subprocess,math
from pathlib import Path
from itertools import product
root=Path(__file__).resolve().parent
pairs=list(product(range(-2,3),repeat=2))
def path(a,b,flat):
    x=z=0
    for leg,n in enumerate((a,b,-a,-b)):
        d=1 if n>0 else -1
        for _ in range(abs(n)):
            if leg%2:z=(z+d*x*(not flat))%5
            else:x=(x+d)%5
    return z
def reps(kind):
    seen={}
    for pair in pairs:
        yield pair,seen.setdefault(path(*pair,kind==3),pair)
def harper():
    g=[1.]*5
    for _ in range(120):
        h=[(4+2*math.cos(math.tau*j/5))*g[j]+g[(j+1)%5]+g[j-1] for j in range(5)]
        g=[x/max(h) for x in h]
    lam=8-max(h)
    assert max(abs((4-2*math.cos(math.tau*j/5)-lam)*g[j]-g[(j+1)%5]-g[j-1]) for j in range(5))<1e-13
    return lam,*g
def configs():
    for kind in range(4):
        for axis in (0,1):
            for pair,rep in reps(kind):
                if pair==rep:yield kind,axis,300,*rep,120,5,.35,.004,*harper()
def launch(name,work,source=None):
    jobs=''.join(' '.join(map(str,c))+'\n' for c in work)
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
work=$(mktemp -d /tmp/product52.XXXXXXXX)
trap 'rm -rf "$work"' EXIT
cd "$work"
cat > wave.cu <<'SOURCE'
"""+(source or (root/'wave.cu').read_text())+"""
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
