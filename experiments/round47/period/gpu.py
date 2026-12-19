"""Run the supplied workload on cloudml device 3 only. No remote files retained."""
import subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
def configs():
    for r,c in [(1,1),(4,1),(1,4),(1,0)]:
        yield 20,21,20,r,c,0,5,8,.08
    for p in (5,10,20,40,80):
        for r,c in sorted(set([(1,1),(p//5,1),(1,p//5),(1,0)])):
            for axis in (0,2):yield 80,81,p,r,c,axis,5,32,.08
    for p in [20,80]:
        for r,c in [(p//5,6),(1,6),(-1,1),(p//5+1,1)]:
            yield 80,81,p,r,c,0,5,32,.08
        for r in [1,p//5]:
            yield 80,81,p,r,1,0,10,32,.08
    for p in [5,40,80,160]:
        for r,c in sorted(set([(1,1),(p//5,1),(1,p//5)])):
            yield 160,161,p,r,c,0,5,32,.08
def launch(name,work):
    jobs=''.join(' '.join(map(str,c))+'\n' for c in work)
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
work=$(mktemp -d /tmp/period47.XXXXXXXX)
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
