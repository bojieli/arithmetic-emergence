import subprocess,sys,json,hashlib
from pathlib import Path
remote="""set -eu
export CUDA_VISIBLE_DEVICES=0
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv >&2
nvcc --version >&2
d=$(mktemp -d /tmp/round53local.XXXXXXXX)
trap 'rm -f "$d/profiles.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/profiles.cu"
nvcc -O3 -std=c++17 -arch=native "$d/profiles.cu" -o "$d/run"
"$d/run" """
suite=dict(reference=(300,120,1),coarse=(320,160,1),wide=(400,200,1),middle=(400,200,.8),fine=(640,320,.5),finewide=(800,400,.5))
def jobs(stage):
    m,h,H=suite[stage]
    return [(m,h,m,d,H) for d in range(3)]
if __name__=='__main__':
    stage=sys.argv[1]
    assert hashlib.sha256(Path('preregistration.md').read_bytes()).hexdigest()==Path('preregistration.sha256').read_text().split()[0]
    args=' '.join(' '.join(map(str,q)) for q in jobs(stage))
    Path(stage+'.args').write_text(args+'\n')
    with open(stage+'.txt.part','wb') as f:
        subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+args],input=Path('profiles.cu').read_bytes(),stdout=f,check=True)
    Path(stage+'.txt.part').replace(stage+'.txt')
