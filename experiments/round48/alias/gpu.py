"""Run the supplied workload on cloudml device 3 only. No remote files retained."""
import subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
def configs():
    for v in (.4,0.):
        for p in [5,10,20]:
            yield p,20,241,4,1200,v,.01,20,3,0,0
        for amp in [1e-6,1e-10,1e-14]:
            yield 20,20,241,4,1200,v,.01,20,3,amp,0
        yield 20,20,241,4,1200,v,.01,20,3,0,1
def launch(name,work,source='wave.cu'):
    jobs=''.join(' '.join(map(str,c))+'\n' for c in work)
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
work=$(mktemp -d /tmp/alias48.XXXXXXXX)
trap 'rm -rf "$work"' EXIT
cd "$work"
cat > wave.cu <<'SOURCE'
"""+(root/source).read_text()+"""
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
