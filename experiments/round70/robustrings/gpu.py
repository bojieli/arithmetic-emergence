"""Single-device CUDA launch on authorized remote host."""
import tempfile,subprocess,math
from pathlib import Path
from itertools import product
root=Path(__file__).resolve().parent
def harper():
    g=[1.]*5
    for _ in range(120):
        h=[(4+2*math.cos(math.tau*j/5))*g[j]+g[(j+1)%5]+g[j-1] for j in range(5)]
        g=[x/max(h) for x in h]
    lam=8-max(h)
    assert max(abs((4-2*math.cos(math.tau*j/5)-lam)*g[j]-g[(j+1)%5]-g[j-1]) for j in range(5))<1e-13
    return lam,*g
import cmath
def cell():
    lam,*G=harper()
    B=math.tau/5
    g={(x,y):sum(cmath.exp(1j*B*(3*x*y-j*y))*G[(x-j)%5]*G[-j] for j in range(5)) for x,y in product(range(5),repeat=2)}
    n=g[0,0].real;g={k:v/n for k,v in g.items()}
    for (x,y),v in g.items():
        assert abs(v-g[(-y)%5,x])<1e-11
        lap=(4-lam)*v
        for d in (-1,1):
            lap-=cmath.exp(-1j*B*3*d*y)*g[(x+d)%5,y]+cmath.exp(1j*B*3*d*x)*g[x,(y+d)%5]
        assert abs(lap)<1e-11
    return lam,*(a for y in range(5) for x in range(5) for a in (g[x,y].real,g[x,y].imag))
pairs=list(product(range(-2,3),repeat=2))
from routes import table
def configs():
    regular=[(1,b) for b in range(-2,3)]+[(-2,-2),(-2,0)]
    for mode in (0,16,64,4,256,1,512,1024):
        for a,b in regular:yield 0,a,b,mode,*cell()
    for k in (0,4,64,1024):
        for a,b in [(1,-2),(1,2),(-2,-2),(-2,0)]:yield 0,a,b,20000+k,*cell()
    for k in (4,16,64):
        for a,b in regular[:5]:yield 3,a,b,k,*cell()
        for a,b in regular:yield 0,a,b,10000+k,*cell()
def launch(name,work,source=None):
    jobs=' '.join(map(str,table()))+'\n'+''.join(' '.join(map(str,c))+'\n' for c in work)
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
test "$(nvidia-smi -i 3 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 84000
work=$(mktemp -d /tmp/fixed70.XXXXXXXX)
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
