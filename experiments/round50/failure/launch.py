import subprocess,sys,json,hashlib
from pathlib import Path
remote="""set -eu
export CUDA_VISIBLE_DEVICES=0
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv >&2
nvcc --version >&2
d=$(mktemp -d /tmp/round50pair.XXXXXXXX)
trap 'rm -f "$d/pair.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/pair.cu"
nvcc -O3 -std=c++17 -arch=native "$d/pair.cu" -o "$d/run"
"$d/run" """
def jobs(stage):
    if stage=='calibration':return [(160,40,160,61,g,0,0,.01) for g in range(4)]
    if stage=='test':
        return [(160,40,160,60,g,0,0,.01) for g in range(4)]+[(160,40,160,240,g,d,v,.005) for g in range(4) for d in range(3) for v in (.3,.47)]
    if stage=='larger':return [(240,60,240,240,g,d,.3,.005) for g in (0,3) for d in range(3)]
    raise ValueError(stage)
if __name__=='__main__':
    stage=sys.argv[1]
    assert hashlib.sha256(Path('preregistration.md').read_bytes()).hexdigest()==Path('preregistration.sha256').read_text().split()[0]
    args=' '.join(' '.join(map(str,q)) for q in jobs(stage))
    Path(stage+'.args').write_text(args+'\n')
    with open(stage+'.txt.part','wb') as f:
        subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+args],input=Path('pair.cu').read_bytes(),stdout=f,check=True)
    Path(stage+'.txt.part').replace(stage+'.txt')
