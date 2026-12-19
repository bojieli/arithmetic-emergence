import subprocess,sys,json,hashlib
from pathlib import Path
remote="""set -eu
export CUDA_VISIBLE_DEVICES=0
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv >&2
nvcc --version >&2
d=$(mktemp -d /tmp/round52mobile.XXXXXXXX)
trap 'rm -f "$d/mobile.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/mobile.cu"
nvcc -O3 -std=c++17 -arch=native "$d/mobile.cu" -o "$d/run"
"$d/run" """
def jobs(stage):
    m,h,T,v,eps,div=300,120,120,.35,.004,5
    if stage=='large':m,h,T=400,160,180
    elif stage=='half':div=10
    elif stage=='heldout':v,eps=.45,.002
    elif stage!='primary':raise ValueError(stage)
    cases=[]
    for g in (range(4) if stage=='primary' else (0,)):
        cases.append((m,h,m,T,g,0,0,.01,div))
        for d in range(3):cases.append((m,h,m,T,g,d,v,eps,div))
    return cases
if __name__=='__main__':
    stage=sys.argv[1]
    assert hashlib.sha256(Path('preregistration.md').read_bytes()).hexdigest()==Path('preregistration.sha256').read_text().split()[0]
    args=' '.join(' '.join(map(str,q)) for q in jobs(stage))
    Path(stage+'.args').write_text(args+'\n')
    with open(stage+'.txt.part','wb') as f:
        subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+args],input=Path('mobile.cu').read_bytes(),stdout=f,check=True)
    Path(stage+'.txt.part').replace(stage+'.txt')
